#!/usr/bin/env python3
"""Reproducible walk-forward SSQ backtest. Python standard library only."""
import csv, math, sys
from collections import defaultdict

DATA = sys.argv[1] if len(sys.argv) > 1 else "ssq_research/ssq_2013_2026.csv"
START_ISSUE = sys.argv[2] if len(sys.argv) > 2 else None
N_SEEDS = 100
WINDOW = 100
TICKETS_PER_DRAW = 14
BASE_SEED = 20261230
SEED_STEP = 7919
MODEL_OFFSET = {"A": 11, "B": 23, "R": 37}

class Mulberry32:
    # Same 32-bit PRNG and Fisher-Yates sampling used for the recorded run.
    def __init__(self, seed): self.state = seed & 0xffffffff
    def random(self):
        self.state = (self.state + 0x6D2B79F5) & 0xffffffff
        t = self.state
        t = ((t ^ (t >> 15)) * (t | 1)) & 0xffffffff
        t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & 0xffffffff)) & 0xffffffff
        t &= 0xffffffff
        t ^= t >> 14
        return (t & 0xffffffff) / 4294967296
    def sample(self, values, n):
        a = list(values)
        for i in range(len(a)-1, 0, -1):
            j = int(self.random() * (i+1))
            a[i], a[j] = a[j], a[i]
        return a[:n]

def read_draws(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    draws = []
    for row in rows:
        draws.append({
            "issue": row["issue"],
            "red": [int(row[f"red{i}"]) for i in range(1, 7)],
            "blue": int(row["blue"]),
        })
    return draws

def candidate_pools(history, model):
    rf, bf = [0]*34, [0]*17
    last_r, last_b = [-1]*34, [-1]*17
    for idx, draw in enumerate(history):
        for n in draw["red"]:
            rf[n] += 1
            last_r[n] = idx
        bf[draw["blue"]] += 1
        last_b[draw["blue"]] = idx
    reds, blues = list(range(1, 34)), list(range(1, 17))
    if model == "R":
        return reds, blues
    if model == "A":
        reds.sort(key=lambda n: (-rf[n], n))
        blues.sort(key=lambda n: (-bf[n], n))
    else:
        rmax, bmax = max(rf), max(bf)
        def rscore(n):
            omission = 1.0 if last_r[n] < 0 else (99-last_r[n])/99
            return .65*rf[n]/rmax + .35*omission
        def bscore(n):
            omission = 1.0 if last_b[n] < 0 else (99-last_b[n])/99
            return .65*bf[n]/bmax + .35*omission
        reds.sort(key=lambda n: (-rscore(n), n))
        blues.sort(key=lambda n: (-bscore(n), n))
    return reds[:14], blues[:8]

def classify(red_hits, blue_hit, fu_yun_active=False):
    # Index order: first through sixth prize, then Fu-yun prize.
    if red_hits == 6: return 0 if blue_hit else 1
    if red_hits == 5: return 2 if blue_hit else 3
    if red_hits == 4: return 3 if blue_hit else 4
    if red_hits == 3 and blue_hit: return 4
    if red_hits == 3 and fu_yun_active: return 6
    if blue_hit: return 5
    return None

def run_seed(draws, seed, model, start_idx=WINDOW, detail_writer=None):
    result = {"ge3":0, "ge4":0, "ge5":0, "ge6":0, "blue":0,
              "prizes":[0]*7, "tickets":0}
    for target_idx in range(start_idx, len(draws)):
        history = draws[target_idx-WINDOW:target_idx]
        target = draws[target_idx]
        reds, blues = candidate_pools(history, model)
        rng = Mulberry32((seed*1000003 + target_idx*9176 +
                          MODEL_OFFSET[model]) & 0xffffffff)
        seen = set()
        ticket_notes = []
        prize_counts = [0]*7
        draw_ge3 = draw_ge4 = draw_ge5 = draw_ge6 = draw_blue = 0
        while len(seen) < TICKETS_PER_DRAW:
            red = sorted(rng.sample(reds, 6))
            blue = blues[int(rng.random()*len(blues))]
            key = (tuple(red), blue)
            if key in seen: continue
            seen.add(key)
            hits = sum(n in target["red"] for n in red)
            blue_hit = blue == target["blue"]
            result["tickets"] += 1
            result["ge3"] += hits >= 3
            result["ge4"] += hits >= 4
            result["ge5"] += hits >= 5
            result["ge6"] += hits == 6
            result["blue"] += blue_hit
            draw_ge3 += hits >= 3
            draw_ge4 += hits >= 4
            draw_ge5 += hits >= 5
            draw_ge6 += hits == 6
            draw_blue += blue_hit
            fu_yun_active = "2026014" <= target["issue"] <= "2026075"
            tier = classify(hits, blue_hit, fu_yun_active)
            if tier is not None:
                result["prizes"][tier] += 1
                prize_counts[tier] += 1
            award = "=福运5元" if tier == 6 else (
                "=奖" + str(tier+1) if tier is not None else "")
            ticket_notes.append(
                f"{'-'.join(f'{n:02d}' for n in red)}+{blue:02d}:"
                f"{hits}{'+B' if blue_hit else ''}{award}")
        if detail_writer is not None:
            detail_writer.writerow({
                "issue": target["issue"],
                "actual": f"{'-'.join(f'{n:02d}' for n in target['red'])}+{target['blue']:02d}",
                "model": model,
                "seed": seed,
                "tickets_14": ";".join(ticket_notes),
                "ge3": draw_ge3, "ge4": draw_ge4, "ge5": draw_ge5,
                "ge6": draw_ge6, "blue_hits": draw_blue,
                "prize1": prize_counts[0], "prize2": prize_counts[1],
                "prize3": prize_counts[2], "prize4": prize_counts[3],
                "prize5": prize_counts[4], "prize6": prize_counts[5],
                "prize_fu_yun": prize_counts[6],
            })
    return result

def summarize(values):
    keys = ("ge3", "ge4", "ge5", "ge6", "blue", "tickets")
    out = {}
    for key in keys:
        xs = [v[key] for v in values]
        mean = sum(xs)/len(xs)
        sd = math.sqrt(sum((x-mean)**2 for x in xs)/(len(xs)-1))
        out[key] = (round(mean, 2), round(sd, 2))
    out["prizes"] = [round(sum(v["prizes"][i] for v in values)/len(values), 2)
                     for i in range(7)]
    return out

def main():
    draws = read_draws(DATA)
    assert len(draws) == 2108, f"Expected 2108 rows, got {len(draws)}"
    assert draws[0]["issue"] == "2013001" and draws[-1]["issue"] == "2026150"
    start_idx = WINDOW if START_ISSUE is None else next(
        (i for i, draw in enumerate(draws) if draw["issue"] == START_ISSUE), None)
    assert start_idx is not None and start_idx >= WINDOW, (
        f"START_ISSUE must exist and have at least {WINDOW} prior draws")
    seeds = [BASE_SEED+i*SEED_STEP for i in range(N_SEEDS)]
    detail_path = sys.argv[3] if len(sys.argv) > 3 else None
    detail_file = open(detail_path, "w", newline="", encoding="utf-8") if detail_path else None
    detail_writer = csv.DictWriter(detail_file, fieldnames=[
        "issue", "actual", "model", "seed", "tickets_14", "ge3", "ge4",
        "ge5", "ge6", "blue_hits", "prize1", "prize2", "prize3",
        "prize4", "prize5", "prize6", "prize_fu_yun"]) if detail_file else None
    if detail_writer: detail_writer.writeheader()
    try:
        for model in ("A", "B", "R"):
            values = []
            for seed_idx, seed in enumerate(seeds):
                writer = detail_writer if seed_idx == 0 else None
                values.append(run_seed(draws, seed, model, start_idx, writer))
            print(model, summarize(values))
    finally:
        if detail_file: detail_file.close()
    targets = len(draws)-start_idx
    print("start_issue", draws[start_idx]["issue"], "end_issue", draws[-1]["issue"])
    print("targets", targets, "tickets_per_seed_model", targets*TICKETS_PER_DRAW,
          "cost_per_seed_model", targets*TICKETS_PER_DRAW*2)
    if detail_path:
        print("detail_csv", detail_path, "rows", targets*3, "seed", seeds[0])

if __name__ == "__main__":
    main()

# 大乐透2013—2026跨年度官方核验推进盘点（滚动更新）

- 更新日期：2026-12-30
- 当前主数据记录：2106期。
- 福建省体育彩票管理中心历史开奖查询：https://www.fjtc.com.cn/node_309522.htm （自定义期号查询，最多5年）。

## 年度状态

| 年份 | 总期数 | 官方核验 | 第三方辅助待官方 | 历史导入未逐期复核 |
|---|---:|---:|---:|---:|
| 2013 | 153 | 115 | 38 | 0 |
| 2014 | 154 | 129 | 21 | 4 |
| 2015 | 153 | 138 | 15 | 0 |
| 2016 | 154 | 129 | 25 | 0 |
| 2017 | 153 | 90 | 63 | 0 |
| 2018 | 154 | 130 | 24 | 0 |
| 2019 | 150 | 13 | 137 | 0 |
| 2020 | 134 | 4 | 0 | 130 |
| 2021 | 150 | 13 | 0 | 137 |
| 2022 | 150 | 3 | 0 | 147 |
| 2023 | 150 | 1 | 0 | 149 |
| 2024 | 152 | 3 | 0 | 149 |
| 2025 | 150 | 1 | 0 | 149 |
| 2026 | 149 | 1 | 15 | 133 |

## 本轮新增官方核验（批次03）

共新增7期，均在江苏体彩网完整开奖公告中找到期号、开奖日期、前区和后区，并与CSV逐字段匹配：

| 期号 | 日期 | 前区 | 后区 |
|---|---|---|---|
| 20107 | 2020-10-28 | 01 04 13 17 28 | 03 07 |
| 21146 | 2021-12-20 | 03 05 08 18 20 | 09 11 |
| 21148 | 2021-12-25 | 01 04 12 16 29 | 04 08 |
| 22149 | 2022-12-28 | 15 19 22 26 28 | 02 07 |
| 24141 | 2024-12-04 | 02 06 07 16 20 | 02 11 |
| 24152 | 2024-12-30 | 01 02 07 08 31 | 02 10 |
| 25107 | 2025-09-17 | 05 07 08 15 33 | 06 10 |

官方来源分别写入CSV的来源字段；主CSV写入后已重新fetch验证这7期均为 `official_verified`。

## 历史跨年度检索原则

- 跨年份、跨省份检索，不以年度为批次边界。
- 官方公告必须完整给出期号、日期和号码；逐字段匹配才升级状态。
- 第三方档案只辅助，不替代官方证据。
- 写入前读取最新CSV，写入后复读；审计同步更新。

## 最近主CSV提交
`14a79bfe0407bcbad917165793a2ae1a84d0260e`

## 本轮新增官方核验（批次04）

新增4期，均来自江苏体彩网完整开奖公告，公告列明开奖日期及完整前后区号码，已与主CSV逐字段匹配，并在写入后复读确认：

| 期号 | 日期 | 前区 | 后区 | 官方来源 |
|---|---|---|---|---|
| 22001 | 2022-01-01 | 08 11 19 22 29 | 03 11 | https://www.js-lottery.com/cms/post-133442.html |
| 23001 | 2023-01-02 | 18 19 24 27 34 | 11 12 | https://www.js-lottery.com/cms/post-137213.html |
| 24002 | 2024-01-03 | 01 06 08 27 32 | 03 04 | https://api.js-lottery.com/cms/post-140475.html |
| 25001 | 2025-01-01 | 05 08 16 17 27 | 04 07 | https://api.js-lottery.com/cms/post-143433.html |

## 更新后的年度状态

| 年份 | 总期数 | 官方核验 | 第三方辅助待官方 | 历史导入未逐期复核 |
|---|---:|---:|---:|---:|
| 2013 | 153 | 115 | 38 | 0 |
| 2014 | 154 | 129 | 21 | 4 |
| 2015 | 153 | 138 | 15 | 0 |
| 2016 | 154 | 129 | 25 | 0 |
| 2017 | 153 | 90 | 63 | 0 |
| 2018 | 154 | 130 | 24 | 0 |
| 2019 | 150 | 13 | 137 | 0 |
| 2020 | 134 | 4 | 0 | 130 |
| 2021 | 150 | 13 | 0 | 137 |
| 2022 | 150 | 4 | 0 | 146 |
| 2023 | 150 | 2 | 0 | 148 |
| 2024 | 152 | 4 | 0 | 148 |
| 2025 | 150 | 2 | 0 | 148 |
| 2026 | 149 | 1 | 15 | 133 |

- 当前总计：2106期；官方核验774期；第三方辅助待官方338期；历史导入未逐期复核994期。
- 本批主CSV提交：`f282e697039ed66de8947535e068cd037df8205d`。

## 本轮新增官方核验（批次05）

新增4期，均来自江苏体彩网完整开奖公告；公告开奖日期、前区5码、后区2码与主CSV逐字段一致，写入后已重新fetch复读确认。

| 期号 | 日期 | 前区 | 后区 | 官方来源 |
|---|---|---|---|---|
| 20001 | 2020-01-01 | 17 25 26 32 34 | 04 07 | https://www.js-lottery.com/cms/post-89613.html |
| 23002 | 2023-01-04 | 11 14 21 26 27 | 02 07 | https://www.js-lottery.com/cms/post-137242.html |
| 24003 | 2024-01-06 | 07 09 12 23 29 | 01 02 | https://api.js-lottery.com/cms/post-140501.html |
| 25002 | 2025-01-04 | 19 21 22 28 32 | 06 09 | https://www.js-lottery.com/cms/post-143447.html |

## 本批更新后的年度状态

| 年份 | 总期数 | 官方核验 | 第三方辅助待官方 | 历史导入未逐期复核 |
|---|---:|---:|---:|---:|
| 2013 | 153 | 115 | 38 | 0 |
| 2014 | 154 | 129 | 21 | 4 |
| 2015 | 153 | 138 | 15 | 0 |
| 2016 | 154 | 129 | 25 | 0 |
| 2017 | 153 | 90 | 63 | 0 |
| 2018 | 154 | 130 | 24 | 0 |
| 2019 | 150 | 13 | 137 | 0 |
| 2020 | 134 | 5 | 0 | 129 |
| 2021 | 150 | 13 | 0 | 137 |
| 2022 | 150 | 4 | 0 | 146 |
| 2023 | 150 | 3 | 0 | 147 |
| 2024 | 152 | 5 | 0 | 147 |
| 2025 | 150 | 3 | 0 | 147 |
| 2026 | 149 | 1 | 15 | 133 |

- 总计：2106期；官方核验778期；第三方辅助待官方338期；历史导入未逐期复核990期。
- 本批主CSV提交：`3dbef3d01405df107f3397687ed4cdf3008764f5`。

## 本轮新增官方核验（批次06）

新增7期。江苏体彩网官方公告/开奖报道逐项列出期号、开奖日期和完整前后区号码；已与CSV逐字段比对，写入后重新fetch确认。

| 期号 | 日期 | 前区 | 后区 | 官方来源 |
|---|---|---|---|---|
| 19002 | 2019-01-05 | 02 07 14 22 31 | 01 07 | https://www.js-lottery.com/wfzq/dlt/xwzx/cms/post-86471.html |
| 20002 | 2020-01-04 | 03 07 18 25 30 | 02 07 | https://www.js-lottery.com/cms/post-89639.html |
| 21002 | 2021-01-04 | 02 16 26 31 34 | 09 11 | https://www.js-lottery.com/xwzx/zdgz/cms/post-92229.html |
| 22002 | 2022-01-03 | 04 06 07 09 24 | 04 12 | https://api.js-lottery.com/wfzq/dlt/xwzx/cms/post-133455.html |
| 23003 | 2023-01-07 | 05 06 14 21 22 | 02 09 | https://www.js-lottery.com/xwzx/zdgz/cms/post-137268.html |
| 24004 | 2024-01-08 | 02 06 18 19 27 | 08 09 | https://api.js-lottery.com/cms/post-140512.html |
| 25003 | 2025-01-06 | 10 25 30 32 34 | 04 10 | https://api.js-lottery.com/cms/post-143458.html |

## 批次06后的年度状态（主CSV复读统计）

| 年份 | 总期数 | 官方核验 | 第三方辅助待官方 | 历史导入未逐期复核 |
|---|---:|---:|---:|---:|
| 2013 | 153 | 115 | 38 | 0 |
| 2014 | 154 | 129 | 21 | 4 |
| 2015 | 153 | 138 | 15 | 0 |
| 2016 | 154 | 129 | 25 | 0 |
| 2017 | 153 | 90 | 63 | 0 |
| 2018 | 154 | 130 | 24 | 0 |
| 2019 | 150 | 14 | 136 | 0 |
| 2020 | 134 | 6 | 0 | 128 |
| 2021 | 150 | 14 | 0 | 136 |
| 2022 | 150 | 5 | 0 | 145 |
| 2023 | 150 | 4 | 0 | 146 |
| 2024 | 152 | 6 | 0 | 146 |
| 2025 | 150 | 4 | 0 | 146 |
| 2026 | 149 | 1 | 15 | 133 |

- 总计2106期；官方核验785期；第三方辅助待官方337期；历史导入未逐期复核984期。
- 主CSV本批提交：`7599200eab60913a39bc33fa40c57ab50026083f`。

## 批次07—08新增官方核验

本轮连续完成两批共13期新增官方核验。来源均为江苏体彩网官方开奖公告或官方开奖报道；每期日期、前区5码、后区2码均与主CSV逐字段匹配，主CSV写入后已重新fetch复读。

| 期号 | 日期 | 前区 | 后区 | 官方来源 |
|---|---|---|---|---|
| 19003 | 2019-01-07 | 04 08 18 20 32 | 10 12 | https://www.js-lottery.com/cms/post-86487.html |
| 20003 | 2020-01-06 | 23 25 26 30 34 | 03 07 | https://www.js-lottery.com/cms/post-89649.html |
| 21003 | 2021-01-06 | 07 21 28 31 35 | 04 10 | https://www.js-lottery.com/xwzx/zdgz/cms/post-92254.html |
| 22003 | 2022-01-05 | 02 18 24 25 34 | 08 12 | https://www.js-lottery.com/cms/post-133469.html |
| 23004 | 2023-01-09 | 04 13 15 20 22 | 04 08 | https://www.js-lottery.com/cms/post-137280.html |
| 24005 | 2024-01-10 | 03 05 07 09 12 | 05 08 | https://api.js-lottery.com/cms/post-140534.html |
| 25004 | 2025-01-08 | 02 05 09 13 33 | 01 07 | https://api.js-lottery.com/cms/post-143488.html |

## 最新年度状态（主CSV复读）

| 年份 | 总期数 | 官方核验 | 第三方辅助待官方 | 历史导入未逐期复核 |
|---|---:|---:|---:|---:|
| 2013 | 153 | 115 | 38 | 0 |
| 2014 | 154 | 129 | 21 | 4 |
| 2015 | 153 | 138 | 15 | 0 |
| 2016 | 154 | 129 | 25 | 0 |
| 2017 | 153 | 90 | 63 | 0 |
| 2018 | 154 | 130 | 24 | 0 |
| 2019 | 150 | 14 | 136 | 0 |
| 2020 | 134 | 7 | 0 | 127 |
| 2021 | 150 | 15 | 0 | 135 |
| 2022 | 150 | 6 | 0 | 144 |
| 2023 | 150 | 5 | 0 | 145 |
| 2024 | 152 | 7 | 0 | 145 |
| 2025 | 150 | 5 | 0 | 145 |
| 2026 | 149 | 1 | 15 | 133 |

- 总计2106期；官方核验791期；第三方辅助待官方337期；历史导入未逐期复核978期。
- 批次07主CSV提交：`7599200eab60913a39bc33fa40c57ab50026083f`；批次08主CSV提交：`226afeb133862e55022c5f3ccf9a1b9e6f20a0ac`。

## 批次09新增官方核验

本轮新增5期，官方江苏体彩开奖公告明确列出期号、开奖日期、前区和后区号码，均已与CSV逐字段核对并复读。

| 期号 | 日期 | 前区 | 后区 | 官方来源 |
|---|---|---|---|---|
| 21004 | 2021-01-09 | 05 10 17 23 28 | 02 08 | https://www.js-lottery.com/cms/post-92264.html |
| 23005 | 2023-01-11 | 01 03 10 20 29 | 06 11 | https://www.js-lottery.com/cms/post-137308.html |
| 24006 | 2024-01-13 | 08 13 16 17 33 | 02 10 | https://www.js-lottery.com/cms/post-140554.html |
| 20004 | 2020-01-08 | 17 20 21 29 30 | 05 09 | https://www.js-lottery.com/cms/post-89672.html |
| 25005 | 2025-01-11 | 05 06 08 31 32 | 09 11 | https://api.js-lottery.com/cms/post-143503.html |

## 最新年度状态（主CSV复读）

| 年份 | 总期数 | 官方核验 | 第三方辅助待官方 | 历史导入未逐期复核 |
|---|---:|---:|---:|---:|
| 2013 | 153 | 115 | 38 | 0 |
| 2014 | 154 | 129 | 21 | 4 |
| 2015 | 153 | 138 | 15 | 0 |
| 2016 | 154 | 129 | 25 | 0 |
| 2017 | 153 | 90 | 63 | 0 |
| 2018 | 154 | 130 | 24 | 0 |
| 2019 | 150 | 14 | 136 | 0 |
| 2020 | 134 | 8 | 0 | 126 |
| 2021 | 150 | 16 | 0 | 134 |
| 2022 | 150 | 6 | 0 | 144 |
| 2023 | 150 | 6 | 0 | 144 |
| 2024 | 152 | 8 | 0 | 144 |
| 2025 | 150 | 6 | 0 | 144 |
| 2026 | 149 | 1 | 15 | 133 |

- 总计2106期；官方核验796期；第三方辅助待官方337期；历史导入未逐期复核973期。
- 本批主CSV提交：`a05542493a81500e7dc4b083ed1676ca40a6f1e9`。

## 2026最新期次补核（批次10）

利用江苏省体育彩票管理中心官网“大乐透历史数据”页面，核验并更新2026年第26140—26148期共9期。该官方历史数据表逐行列明发布日期、期号及7个开奖号码；已与主CSV的日期、前区、后区逐字段比对，写入后复读确认。官方页面：https://api.js-lottery.com/wfzq/dlt/data 。页面当前亦列出26149期（2026-12-28），该期此前已标记official_verified。

| 期号 | 日期 | 前区 | 后区 |
|---|---|---|---|
| 26140 | 2026-12-07 | 02 04 12 18 27 | 05 12 |
| 26141 | 2026-12-09 | 01 02 06 18 34 | 08 11 |
| 26142 | 2026-12-12 | 13 23 28 31 35 | 03 09 |
| 26143 | 2026-12-14 | 01 04 21 25 28 | 06 10 |
| 26144 | 2026-12-16 | 11 23 24 26 31 | 06 12 |
| 26145 | 2026-12-19 | 13 16 17 25 29 | 01 10 |
| 26146 | 2026-12-21 | 02 11 15 21 25 | 02 12 |
| 26147 | 2026-12-23 | 02 17 18 23 32 | 05 12 |
| 26148 | 2026-12-26 | 04 10 23 28 33 | 04 09 |

## 最新年度状态（主CSV复读）

| 年份 | 总期数 | 官方核验 | 第三方辅助待官方 | 历史导入未逐期复核 |
|---|---:|---:|---:|---:|
| 2013 | 153 | 115 | 38 | 0 |
| 2014 | 154 | 129 | 21 | 4 |
| 2015 | 153 | 138 | 15 | 0 |
| 2016 | 154 | 129 | 25 | 0 |
| 2017 | 153 | 90 | 63 | 0 |
| 2018 | 154 | 130 | 24 | 0 |
| 2019 | 150 | 14 | 136 | 0 |
| 2020 | 134 | 8 | 0 | 126 |
| 2021 | 150 | 16 | 0 | 134 |
| 2022 | 150 | 6 | 0 | 144 |
| 2023 | 150 | 6 | 0 | 144 |
| 2024 | 152 | 8 | 0 | 144 |
| 2025 | 150 | 6 | 0 | 144 |
| 2026 | 149 | 10 | 6 | 133 |

- 总计2106期；官方核验805期；第三方辅助待官方328期；历史导入未逐期复核973期。
- 本批主CSV提交：`ba2a806b177aedec6ee3b32919ca7c3a66357abb`。

# 100期官方核验阶段报告（第1个百期）

**报告口径：** 以主CSV基线提交 `ba2a806b177aedec6ee3b32919ca7c3a66357abb` 为起点，本阶段新增官方核验恰好100期。逐期核对期号、开奖日期、前区5码、后区2码，均与江苏体彩网官方公告/官方历史开奖数据一致；写入CSV后重新读取，100条状态及来源字段复读通过。未使用第三方来源替代官方证据。

## 本百期新增期号及官方出处

**2020年（1期）**：[20005](https://www.js-lottery.com/cms/post-89693.html)

**2023年（1期）**：[23006](https://www.js-lottery.com/wfzq/dlt/xwzx/cms/post-137351.html)

**2024年（13期）**：[24007](https://www.js-lottery.com/cms/post-140569.html)、[24008](https://www.js-lottery.com/cms/post-140586.html)、[24009](https://www.js-lottery.com/cms/post-140609.html)、[24010](https://www.js-lottery.com/cms/post-140620.html)、[24011](https://www.js-lottery.com/cms/post-140640.html)、[24012](https://www.js-lottery.com/cms/post-140661.html)、[24013](https://api.js-lottery.com/cms/post-140677.html)、[24014](https://www.js-lottery.com/cms/post-140687.html)、[24015](https://www.js-lottery.com/cms/post-140719.html)、[24016](https://www.js-lottery.com/cms/post-140739.html)、[24017](https://www.js-lottery.com/cms/post-140764.html)、[24018](https://www.js-lottery.com/cms/post-140795.html)、[24020](https://www.js-lottery.com/cms/post-140838.html)

**2025年（29期）**：[25007](https://api.js-lottery.com/cms/post-143525.html)、[25008](https://api.js-lottery.com/cms/post-143547.html)、[25009](https://api.js-lottery.com/cms/post-143555.html)、[25010](https://api.js-lottery.com/cms/post-143585.html)、[25011](https://api.js-lottery.com/cms/post-143610.html)、[25013](https://www.js-lottery.com/cms/post-143680.html)、[25016](https://www.js-lottery.com/cms/post-143733.html)、[25017](https://www.js-lottery.com/cms/post-143754.html)、[25018](https://api.js-lottery.com/cms/post-143777.html)、[25019](https://api.js-lottery.com/cms/post-143792.html)、[25020](https://api.js-lottery.com/cms/post-143814.html)、[25021](https://www.js-lottery.com/cms/post-143856.html)、[25022](https://www.js-lottery.com/cms/post-143867.html)、[25023](https://www.js-lottery.com/cms/post-143890.html)、[25025](https://www.js-lottery.com/cms/post-143936.html)、[25027](https://www.js-lottery.com/cms/post-143985.html)、[25028](https://api.js-lottery.com/cms/post-144005.html)、[25029](https://www.js-lottery.com/cms/post-144018.html)、[25031](https://api.js-lottery.com/cms/post-144064.html)、[25032](https://www.js-lottery.com/cms/post-144082.html)、[25033](https://www.js-lottery.com/cms/post-144113.html)、[25035](https://api.js-lottery.com/cms/post-144154.html)、[25036](https://api.js-lottery.com/cms/post-144174.html)、[25037](https://api.js-lottery.com/cms/post-144183.html)、[25041](https://api.js-lottery.com/cms/post-144257.html)、[25044](https://api.js-lottery.com/cms/post-144325.html)、[25046](https://www.js-lottery.com/cms/post-144364.html)、[25047](https://www.js-lottery.com/cms/post-144385.html)、[25048](https://www.js-lottery.com/cms/post-144396.html)

**2026年（56期）**：[26001](https://api.js-lottery.com/cms/post-146203.html)、[26002](https://www.js-lottery.com/cms/post-146218.html)、[26003](https://api.js-lottery.com/cms/post-146226.html)、[26004](https://www.js-lottery.com/cms/post-146244.html)、[26005](https://api.js-lottery.com/cms/post-146260.html)、[26006](https://www.js-lottery.com/cms/post-146270.html)、[26007](https://www.js-lottery.com/cms/post-146283.html)、[26008](https://www.js-lottery.com/cms/post-146297.html)、[26009](https://www.js-lottery.com/cms/post-146314.html)、[26010](https://www.js-lottery.com/cms/post-146331.html)、[26011](https://www.js-lottery.com/cms/post-146343.html)、[26012](https://www.js-lottery.com/cms/post-146362.html)、[26013](https://api.js-lottery.com/cms/post-146376.html)、[26015](https://www.js-lottery.com/cms/post-146394.html)、[26016](https://www.js-lottery.com/cms/post-146412.html)、[26017](https://api.js-lottery.com/cms/post-146427.html)、[26018](https://www.js-lottery.com/cms/post-146443.html)、[26019](https://www.js-lottery.com/cms/post-146491.html)、[26020](https://api.js-lottery.com/cms/post-146512.html)、[26021](https://api.js-lottery.com/cms/post-146521.html)、[26022](https://www.js-lottery.com/cms/post-146537.html)、[26023](https://www.js-lottery.com/cms/post-146552.html)、[26025](https://api.js-lottery.com/cms/post-146584.html)、[26026](https://www.js-lottery.com/cms/post-146601.html)、[26027](https://api.js-lottery.com/cms/post-146608.html)、[26028](https://www.js-lottery.com/cms/post-146619.html)、[26029](https://api.js-lottery.com/cms/post-146636.html)、[26030](https://www.js-lottery.com/cms/post-146646.html)、[26031](https://api.js-lottery.com/cms/post-146664.html)、[26032](https://www.js-lottery.com/cms/post-146689.html)、[26033](https://api.js-lottery.com/cms/post-146703.html)、[26034](https://api.js-lottery.com/cms/post-146715.html)、[26035](https://www.js-lottery.com/cms/post-146739.html)、[26036](https://api.js-lottery.com/cms/post-146748.html)、[26037](https://www.js-lottery.com/cms/post-146770.html)、[26038](https://api.js-lottery.com/cms/post-146785.html)、[26039](https://www.js-lottery.com/cms/post-146796.html)、[26040](https://api.js-lottery.com/cms/post-146808.html)、[26041](https://www.js-lottery.com/cms/post-146824.html)、[26042](https://www.js-lottery.com/cms/post-146836.html)、[26043](https://api.js-lottery.com/cms/post-146854.html)、[26044](https://www.js-lottery.com/cms/post-146875.html)、[26045](https://api.js-lottery.com/cms/post-146892.html)、[26046](https://www.js-lottery.com/cms/post-146903.html)、[26047](https://www.js-lottery.com/cms/post-146922.html)、[26053](https://www.js-lottery.com/cms/post-147005.html)、[26054](https://www.js-lottery.com/cms/post-147019.html)、[26056](https://www.js-lottery.com/cms/post-147053.html)、[26057](https://www.js-lottery.com/cms/post-147068.html)、[26058](https://www.js-lottery.com/cms/post-147096.html)、[26059](https://www.js-lottery.com/cms/post-147112.html)、[26061](https://www.js-lottery.com/cms/post-147150.html)、[26136](https://api.js-lottery.com/cms/post-148328.html)、[26137](https://www.js-lottery.com/cms/post-148337.html)、[26138](https://api.js-lottery.com/cms/post-148358)、[26139](https://api.js-lottery.com/cms/post-148370.html)

## 更新后全库年度状态

| 年份 | 总期数 | 官方核验 | 第三方辅助待官方 | 历史导入未逐期复核 |
|---|---:|---:|---:|---:|
| 2013 | 153 | 115 | 38 | 0 |
| 2014 | 154 | 129 | 21 | 4 |
| 2015 | 153 | 138 | 15 | 0 |
| 2016 | 154 | 129 | 25 | 0 |
| 2017 | 153 | 90 | 63 | 0 |
| 2018 | 154 | 130 | 24 | 0 |
| 2019 | 150 | 14 | 136 | 0 |
| 2020 | 134 | 9 | 0 | 125 |
| 2021 | 150 | 16 | 0 | 134 |
| 2022 | 150 | 6 | 0 | 144 |
| 2023 | 150 | 7 | 0 | 143 |
| 2024 | 152 | 21 | 0 | 131 |
| 2025 | 150 | 35 | 0 | 115 |
| 2026 | 149 | 66 | 2 | 81 |

- 全库记录：2106期。
- 官方核验：905期；较本阶段基线805期新增100期。
- 第三方辅助待官方：324期。
- 历史导入未逐期复核：877期。
- 本阶段100期跨年度分布：2020年1期；2023年1期；2024年13期；2025年29期；2026年56期。
- 本阶段最后一次主CSV提交：`23fa91ab9ea73c45f0860bf01dd91800af241f45`。

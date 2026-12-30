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


# 100期官方核验阶段报告（第2个百期，跨年度批次）

**核验基线：** 主CSV提交 `23fa91ab9ea73c45f0860bf01dd91800af241f45`（官方核验905期）。与当前主CSV逐期比较后，新增官方核验 **104期**，已超过100期报告阈值。由于期间仓库有并行批次写入，本报告按基线差异实报104期，不人为截断；后续批次以本报告提交时的主CSV状态为新起点。

**核验口径：** 逐期检查期号、开奖日期、前区5码、后区2码及官方来源URL；只有官方体彩公告/官方历史开奖数据明确展示完整号码并与CSV字段一致才计入官方核验。更新后重新读取主CSV，并核对记录状态及来源字段。第三方或历史导入数据不计入本批。

## 本批新增官方核验记录

| 期号 | 开奖日期 | 前区5码 | 后区2码 | 官方出处 |
|---|---|---|---|---|
| 2025006 | 2025-01-13 | 03 04 13 19 35 | 03 10 | [官方公告](https://www.js-lottery.com/xwzx/zdgz/cms/post-143519.html) |
| 2025012 | 2025-02-08 | 02 18 19 21 25 | 02 11 | [官方公告](https://www.js-lottery.com/xwzx/zdgz/cms/post-143689.html) |
| 2025030 | 2025-03-22 | 03 09 14 24 28 | 06 07 | [官方公告](https://www.js-lottery.com/xwzx/zdgz/cms/post-144141.html) |
| 2025034 | 2025-03-31 | 04 15 22 28 33 | 06 08 | [官方公告](https://www.js-lottery.com/xwzx/zdgz/cms/post-144141.html) |
| 2025038 | 2025-04-09 | 07 08 20 26 34 | 08 09 | [官方公告](https://api.js-lottery.com/cms/post-144197.html) |
| 2025039 | 2025-04-12 | 03 07 14 15 19 | 06 10 | [官方公告](https://api.js-lottery.com/cms/post-144214.html) |
| 2025040 | 2025-04-14 | 02 08 16 31 32 | 04 12 | [官方公告](https://www.js-lottery.com/cms/post-144230.html) |
| 2025049 | 2025-05-05 | 09 20 22 29 34 | 03 08 | [官方公告](https://api.js-lottery.com/cms/post-144403.html) |
| 2025050 | 2025-05-07 | 15 18 20 21 34 | 04 10 | [官方公告](https://www.js-lottery.com/cms/post-144430.html) |
| 2025051 | 2025-05-10 | 02 04 13 29 31 | 05 12 | [官方公告](https://api.js-lottery.com/cms/post-144457.html) |
| 2025052 | 2025-05-12 | 02 04 11 29 30 | 02 08 | [官方公告](https://api.js-lottery.com/cms/post-144465.html) |
| 2025053 | 2025-05-14 | 14 23 29 30 33 | 06 12 | [官方公告](https://api.js-lottery.com/cms/post-144490.html) |
| 2025054 | 2025-05-17 | 03 12 16 21 29 | 01 02 | [官方公告](https://www.js-lottery.com/cms/post-144504.html) |
| 2025055 | 2025-05-19 | 08 10 25 29 30 | 01 02 | [官方公告](https://www.js-lottery.com/cms/post-144521.html) |
| 2025056 | 2025-05-21 | 12 15 28 29 32 | 08 11 | [官方公告](https://www.js-lottery.com/cms/post-144549.html) |
| 2025057 | 2025-05-24 | 09 10 11 12 29 | 01 10 | [官方公告](https://www.js-lottery.com/cms/post-144577.html) |
| 2025058 | 2025-05-26 | 06 11 15 21 23 | 01 07 | [官方公告](https://www.js-lottery.com/cms/post-144593.html) |
| 2025059 | 2025-05-28 | 03 09 10 11 26 | 01 02 | [官方公告](https://api.js-lottery.com/cms/post-144614.html) |
| 2025060 | 2025-05-31 | 12 14 19 33 34 | 01 07 | [官方公告](https://www.js-lottery.com/cms/post-144645.html) |
| 2025061 | 2025-06-02 | 02 11 16 23 28 | 05 10 | [官方公告](https://www.js-lottery.com/cms/post-144650.html) |
| 2025062 | 2025-06-04 | 14 20 27 28 29 | 06 10 | [官方公告](https://www.js-lottery.com/cms/post-144683.html) |
| 2025063 | 2025-06-07 | 05 18 26 29 32 | 07 10 | [官方公告](https://api.js-lottery.com/cms/post-144708.html) |
| 2025064 | 2025-06-09 | 05 10 18 20 34 | 01 08 | [官方公告](https://api.js-lottery.com/cms/post-144723.html) |
| 2025065 | 2025-06-11 | 07 25 32 33 35 | 04 09 | [官方公告](https://api.js-lottery.com/cms/post-144741.html) |
| 2025066 | 2025-06-14 | 15 18 27 28 34 | 03 06 | [官方公告](https://api.js-lottery.com/cms/post-144769.html) |
| 2025067 | 2025-06-16 | 06 10 12 21 22 | 01 06 | [官方公告](https://www.js-lottery.com/cms/post-144793.html) |
| 2025068 | 2025-06-18 | 01 04 17 20 22 | 04 10 | [官方公告](https://www.js-lottery.com/cms/post-144825.html) |
| 2025069 | 2025-06-21 | 04 06 07 33 34 | 09 10 | [官方公告](https://api.js-lottery.com/cms/post-144849.html) |
| 2025070 | 2025-06-23 | 08 09 15 20 22 | 04 12 | [官方公告](https://api.js-lottery.com/cms/post-144858.html) |
| 2025071 | 2025-06-25 | 01 08 25 31 33 | 05 11 | [官方公告](https://www.js-lottery.com/cms/post-144879.html) |
| 2025072 | 2025-06-28 | 04 07 15 24 29 | 01 04 | [官方公告](https://api.js-lottery.com/cms/post-144899.html) |
| 2025073 | 2025-06-30 | 01 04 17 33 34 | 03 09 | [官方公告](https://www.js-lottery.com/cms/post-144910.html) |
| 2025075 | 2025-07-05 | 08 12 16 19 35 | 06 09 | [官方公告](https://www.js-lottery.com/cms/post-144947.html) |
| 2025076 | 2025-07-07 | 11 18 22 25 29 | 04 12 | [官方公告](https://www.js-lottery.com/cms/post-144960.html) |
| 2025077 | 2025-07-09 | 12 14 16 19 28 | 01 04 | [官方公告](https://www.js-lottery.com/cms/post-144987.html) |
| 2025078 | 2025-07-12 | 07 10 15 21 24 | 05 06 | [官方公告](https://www.js-lottery.com/cms/post-145000.html) |
| 2025079 | 2025-07-14 | 02 14 32 34 35 | 05 11 | [官方公告](https://www.js-lottery.com/cms/post-145010.html) |
| 2025080 | 2025-07-16 | 09 10 18 22 24 | 03 12 | [官方公告](https://api.js-lottery.com/cms/post-145021.html) |
| 2025081 | 2025-07-19 | 01 04 06 15 18 | 02 03 | [官方公告](https://www.js-lottery.com/cms/post-145042.html) |
| 2025082 | 2025-07-21 | 02 03 04 12 26 | 01 08 | [官方公告](https://www.js-lottery.com/cms/post-145063.html) |
| 2025083 | 2025-07-23 | 12 17 18 20 34 | 02 05 | [官方公告](https://www.js-lottery.com/cms/post-145079.html) |
| 2026014 | 2026-02-02 | 16 18 23 34 35 | 01 06 | [官方公告](https://api.js-lottery.com/cms/post-146384.html) |
| 2026048 | 2026-05-04 | 11 17 20 23 35 | 01 10 | [官方公告](https://www.js-lottery.com/cms/post-146927.html) |
| 2026049 | 2026-05-06 | 01 06 14 15 17 | 02 03 | [官方公告](https://api.js-lottery.com/cms/post-146941.html) |
| 2026050 | 2026-05-09 | 06 10 14 23 33 | 08 10 | [官方公告](https://www.js-lottery.com/cms/post-146958.html) |
| 2026051 | 2026-05-11 | 13 18 28 32 33 | 02 11 | [官方公告](https://www.js-lottery.com/cms/post-146982.html) |
| 2026052 | 2026-05-13 | 02 03 20 28 33 | 02 12 | [官方公告](https://www.js-lottery.com/cms/post-146994.html) |
| 2026062 | 2026-06-06 | 07 15 20 24 29 | 04 10 | [官方公告](https://www.js-lottery.com/cms/post-147172.html) |
| 2026063 | 2026-06-08 | 03 15 20 29 31 | 01 12 | [官方公告](https://www.js-lottery.com/cms/post-147186.html) |
| 2026065 | 2026-06-13 | 04 11 12 13 25 | 04 08 | [官方公告](https://www.js-lottery.com/cms/post-147227.html) |
| 2026067 | 2026-06-17 | 06 16 18 19 28 | 07 11 | [官方公告](https://www.js-lottery.com/cms/post-147266.html) |
| 2026068 | 2026-06-20 | 03 11 12 21 22 | 06 10 | [官方公告](https://www.js-lottery.com/cms/post-147288.html) |
| 2026069 | 2026-06-22 | 12 19 21 24 29 | 03 10 | [官方公告](https://www.js-lottery.com/cms/post-147301.html) |
| 2026070 | 2026-06-24 | 04 05 15 21 32 | 02 11 | [官方公告](https://www.js-lottery.com/cms/post-147319.html) |
| 2026071 | 2026-06-27 | 05 13 22 26 32 | 02 03 | [官方公告](https://www.js-lottery.com/cms/post-147338.html) |
| 2026072 | 2026-06-29 | 01 13 26 29 30 | 09 11 | [官方公告](https://api.js-lottery.com/cms/post-147357.html) |
| 2026074 | 2026-07-04 | 01 04 10 23 25 | 01 12 | [官方公告](https://www.js-lottery.com/cms/post-147392.html) |
| 2026075 | 2026-07-06 | 01 06 16 18 26 | 04 10 | [官方公告](https://www.js-lottery.com/cms/post-147411.html) |
| 2026076 | 2026-07-08 | 15 20 27 28 35 | 02 11 | [官方公告](https://www.js-lottery.com/cms/post-147422.html) |
| 2026077 | 2026-07-11 | 04 14 19 24 27 | 06 07 | [官方公告](https://www.js-lottery.com/cms/post-147444.html) |
| 2026079 | 2026-07-15 | 06 08 23 26 27 | 05 12 | [官方公告](https://www.js-lottery.com/cms/post-147467.html) |
| 2026080 | 2026-07-18 | 05 10 15 21 23 | 07 08 | [官方公告](https://www.js-lottery.com/cms/post-147484.html) |
| 2026081 | 2026-07-20 | 08 16 18 24 34 | 09 12 | [官方公告](https://www.js-lottery.com/cms/post-147499.html) |
| 2026089 | 2026-08-08 | 03 07 12 14 26 | 05 11 | [官方公告](https://www.js-lottery.com/cms/post-147661.html) |
| 2026090 | 2026-08-10 | 09 14 17 19 24 | 02 09 | [官方公告](https://api.js-lottery.com/cms/post-147673.html) |
| 2026091 | 2026-08-12 | 03 04 07 12 32 | 01 02 | [官方公告](https://www.js-lottery.com/cms/post-147695.html) |
| 2026092 | 2026-08-15 | 12 16 19 29 33 | 07 09 | [官方公告](https://www.js-lottery.com/cms/post-147706.html) |
| 2026093 | 2026-08-17 | 08 10 22 26 29 | 03 10 | [官方公告](https://www.js-lottery.com/cms/post-147719.html) |
| 2026094 | 2026-08-19 | 05 14 15 17 33 | 01 07 | [官方公告](https://www.js-lottery.com/cms/post-147730.html) |
| 2026095 | 2026-08-22 | 04 06 08 10 14 | 04 05 | [官方公告](https://www.js-lottery.com/cms/post-147744.html) |
| 2026096 | 2026-08-24 | 08 09 10 11 25 | 04 12 | [官方公告](https://www.js-lottery.com/cms/post-147760.html) |
| 2026098 | 2026-08-29 | 07 09 18 19 21 | 02 09 | [官方公告](https://www.js-lottery.com/cms/post-147787.html) |
| 2026099 | 2026-08-31 | 02 17 20 29 33 | 08 09 | [官方公告](https://www.js-lottery.com/cms/post-147803.html) |
| 2026101 | 2026-09-05 | 09 11 18 26 33 | 09 11 | [官方公告](https://www.js-lottery.com/cms/post-147828.html) |
| 2026103 | 2026-09-09 | 03 16 17 32 35 | 02 12 | [官方公告](https://www.js-lottery.com/cms/post-147855.html) |
| 2026104 | 2026-09-12 | 01 06 14 15 26 | 08 09 | [官方公告](https://www.js-lottery.com/cms/post-147869.html) |
| 2026105 | 2026-09-14 | 10 14 30 33 34 | 09 12 | [官方公告](https://www.js-lottery.com/cms/post-147889.html) |
| 2026107 | 2026-09-19 | 02 05 07 14 22 | 04 10 | [官方公告](https://www.js-lottery.com/cms/post-147915.html) |
| 2026108 | 2026-09-21 | 01 05 07 21 35 | 01 04 | [官方公告](https://www.js-lottery.com/cms/post-147937.html) |
| 2026109 | 2026-09-23 | 12 14 16 27 34 | 04 08 | [官方公告](https://www.js-lottery.com/cms/post-147953.html) |
| 2026110 | 2026-09-26 | 03 24 25 26 35 | 07 09 | [官方公告](https://www.js-lottery.com/cms/post-147965.html) |
| 2026111 | 2026-09-28 | 10 11 17 26 29 | 01 03 | [官方公告](https://api.js-lottery.com/cms/post-147976.html) |
| 2026112 | 2026-09-30 | 01 03 05 10 22 | 03 09 | [官方公告](https://www.js-lottery.com/cms/post-147994.html) |
| 2026113 | 2026-10-05 | 02 04 06 10 11 | 01 10 | [官方公告](https://api.js-lottery.com/cms/post-147999.html) |
| 2026114 | 2026-10-07 | 08 12 15 29 30 | 09 12 | [官方公告](https://www.js-lottery.com/cms/post-148006.html) |
| 2026115 | 2026-10-10 | 12 20 32 33 35 | 06 07 | [官方公告](https://www.js-lottery.com/cms/post-148030.html) |
| 2026116 | 2026-10-12 | 09 18 22 25 35 | 01 10 | [官方公告](https://www.js-lottery.com/cms/post-148040) |
| 2026117 | 2026-10-14 | 04 13 19 29 31 | 02 12 | [官方公告](https://www.js-lottery.com/cms/post-148054.html) |
| 2026119 | 2026-10-19 | 03 06 20 24 32 | 04 07 | [官方公告](https://api.js-lottery.com/cms/post-148095.html) |
| 2026120 | 2026-10-21 | 01 06 10 15 32 | 03 04 | [官方公告](https://www.js-lottery.com/cms/post-148104.html) |
| 2026121 | 2026-10-24 | 06 08 19 24 25 | 01 08 | [官方公告](https://www.js-lottery.com/cms/post-148123.html) |
| 2026122 | 2026-10-26 | 02 14 21 22 24 | 02 12 | [官方公告](https://www.js-lottery.com/cms/post-148130.html) |
| 2026123 | 2026-10-28 | 13 18 19 20 28 | 09 11 | [官方公告](https://api.js-lottery.com/cms/post-148153.html) |
| 2026125 | 2026-11-02 | 12 13 23 25 29 | 07 10 | [官方公告](https://www.js-lottery.com/cms/post-148183.html) |
| 2026126 | 2026-11-04 | 05 11 17 25 34 | 04 06 | [官方公告](https://api.js-lottery.com/cms/post-148195.html) |
| 2026127 | 2026-11-07 | 05 06 17 18 27 | 03 12 | [官方公告](https://api.js-lottery.com/cms/post-148210.html) |
| 2026128 | 2026-11-09 | 03 13 20 25 34 | 09 12 | [官方公告](https://api.js-lottery.com/cms/post-148224.html) |
| 2026129 | 2026-11-11 | 02 12 14 17 33 | 07 08 | [官方公告](https://api.js-lottery.com/cms/post-148233.html) |
| 2026130 | 2026-11-14 | 01 07 11 27 29 | 02 06 | [官方公告](https://api.js-lottery.com/cms/post-148247.html) |
| 2026131 | 2026-11-16 | 02 11 18 19 29 | 04 07 | [官方公告](https://api.js-lottery.com/cms/post-148254.html) |
| 2026132 | 2026-11-18 | 02 09 16 26 35 | 06 11 | [官方公告](https://api.js-lottery.com/cms/post-148272.html) |
| 2026133 | 2026-11-21 | 10 11 25 30 32 | 09 10 | [官方公告](https://api.js-lottery.com/cms/post-148285.html) |
| 2026134 | 2026-11-23 | 04 15 17 24 31 | 06 09 | [官方公告](https://api.js-lottery.com/cms/post-148300.html) |
| 2026135 | 2026-11-25 | 01 08 20 24 33 | 03 04 | [官方公告](https://api.js-lottery.com/cms/post-148311.html) |

## 当前年度状态（主CSV复读）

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
| 2025 | 150 | 76 | 0 | 74 |
| 2026 | 149 | 129 | 0 | 20 |

- 全库记录：2106期。
- 官方核验：1009期（47.91%）。
- 第三方辅助待官方：322期。
- 历史导入未逐期复核：775期。
- 本报告基线官方核验：905期；本批新增：104期。
- 本报告主CSV最新提交：`bc19deb46817e60d846a63fd4775c0ef1798c180`。


## 2026-12-30 跨年度批次100报告（最新复读）

- 本批新增官方核验：100期（2020年4期、2021年16期、2025年62期、2026年18期）。
- 主CSV复读累计：2106期；官方已核验1180期；第三方辅助待官方297期；历史导入未逐期复核629期。
- 年度明细及本批具体期号见：`audits/cross_year_official_verification_batch100_2026-12-30.md`。
- 主CSV写入后复读确认，以上为当前仓库状态字段统计，不代表对历史上所有官方链接进行了本次重新访问。


## 2026-12-30 第二批跨年度100期更新

- 本批新增官方来源核验标记100期：2022年13期、2023年87期。
- 主CSV复读累计：2106期；官方已核验1280期；第三方辅助待官方297期；历史导入未逐期复核529期。
- 年度统计及本批期号清单见：`audits/cross_year_official_verification_batch100_2026-12-30_part2.md`。
- 统计以主CSV当前 `verification_status` 字段为准；未找到官方公告的期次继续保留待补状态。


## 2026-12-30 第三批跨年度150期更新

- 本批新增官方来源核验150期：2022年46期、2023年27期、2024年77期。
- 主CSV复读累计：2106期；官方已核验1430期；第三方辅助待官方297期；历史导入未逐期复核379期。
- 年度状态、全部期号清单及方法见：`audits/cross_year_official_verification_batch150_2026-12-30.md`。
- 仍有676期未标记官方核验；继续跨年度批量推进。
- 统计以主CSV当前 `verification_status` 字段为准；未找到官方公告的期次继续保留待补状态。


## 2026-12-30 第四批跨年度200期更新

- 本批新增官方来源核验200期：2019年10期、2020年51期、2021年56期、2022年37期、2023年7期、2024年39期。
- 本批开始时主CSV官方已核验1430期；本批新增200期；完成后累计官方已核验1630期。
- 主CSV复读累计：2106期；官方已核验1630期；第三方辅助待官方287期；历史导入未逐期复核189期。
- 本批完整期号清单、年度累计表及方法见：`audits/cross_year_official_verification_batch200_2026-12-30.md`。
- 尚有476期未标记官方核验；继续跨年度推进，官方公告找不到的记录保留待补状态，不用第三方来源冒充官方核验。

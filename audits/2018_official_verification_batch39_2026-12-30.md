# 2018年超级大乐透年度核验启动批次

核验日期：2026-12-30

## 本批官方确认并升级

| 期号 | 日期 | 前区 | 后区 | 官方来源 |
|---|---|---|---|---|
| 18001 | 2018-01-01 | 01 13 22 25 35 | 03 04 | https://www.js-lottery.com/cms/post-81256.html |
| 18154 | 2018-12-31 | 14 22 23 26 30 | 03 05 | https://www.js-lottery.com/cms/post-86407.html |

两条江苏体彩网官方开奖公告均明确玩法、期号、日期和完整号码，与主CSV四项字段完全一致，故由 historical_record_imported_not_individually_rechecked 升级为 official_verified。

## 年度背景与后续工作

- 2018年主CSV共154期，年度范围18001—18154。
- 旺彩2018年度归档列出154期完整开奖号码，可用于批量交叉核对：https://h5.wcssq.cn/list/daletou/2018
- cai8 2018年度归档亦列出全年154期，作为第二个第三方参照：https://cai8.wang/lottery/dlt/history/2018
- 本批只对上述两期取得并核对了官方完整公告，不将第三方年度归档当作官方凭证。

## 写入复核

主CSV更新后重新读取目标行，确认两期号码及 official_verified 状态无误。

本批新增官方核验：2期。2018年其余期号继续按年度批量方法核对。

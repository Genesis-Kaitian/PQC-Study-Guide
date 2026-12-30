---
template: lesson.html
kind: case
---

# 图解 · 两场发奖　同一笔奖励为什么留下几种记录？

一笔奖励可以出现许多次「通过」。把每一处通过的对象写出来，再判断自己能说到哪里。

## 春季，先找同一笔编号

| 检查谁发起 | 检查执行 | 检查历史 |
| --- | --- | --- |
| 金库签了 A1 | 合约回退，未转账 | A1 的记录已稳定 |

A1 在第一个问题上有肯定答案。执行时的金库余额不够，所以阿梨的余额仍是 10 枚。即使包含 A1 的区块获得最终确认，结果也依然是这次付款失败。

| 另一个请求 | 检查执行 | 检查历史 |
| --- | --- | --- |
| 金库又签了 A2 | 阿梨增加 5 枚 | A2 的记录也已稳定 |

A2 的成功没有把 A1 改成成功。要说明阿梨增加了几枚，读者需要知道这是两笔交易，还要找到匹配的代币账。

## 秋季，换一份账再看

| 想确定的事 | 对应的材料 | 单靠它还看不出什么 |
| --- | --- | --- |
| 批次什么时候公开 | 主网中的发布记录 | 每个人实际分得多少 |
| 第 7 段对不对 | 承诺、位置、片段、证明 | 其余部分是否都能取得 |
| 能否还原并复核 | 足量有效数据与二层规则 | 半年后哪里仍有副本 |

> **读图边界**　这两条线按读者提出问题的顺序排列。真实网络会在对含数据的区块表态时考虑数据可用性。
> 

**查读原文**　[EIP-658 交易收据](https://eips.ethereum.org/EIPS/eip-658)　·　[权益证明与最终性](https://ethereum.org/zh/developers/docs/consensus-mechanisms/pos/)　·　[乐观 Rollup](https://ethereum.org/zh/developers/docs/scaling/optimistic-rollups/)　·　[EIP-7594](https://eips.ethereum.org/EIPS/eip-7594)　·　[Fulu 分叉选择](https://github.com/ethereum/consensus-specs/blob/master/specs/fulu/fork-choice.md)

---
template: lesson.html
kind: case
---

# 附页 · 账户与协议　怎样让账户采用新规则，让原钥退出？

这两页把案例中的问题对应到以太坊规范。资料核对至 2026 年 12 月 22 日。提案分工相互关联，编号顺序不代表实施顺序。

## 已能说明的能力

Pectra 已在以太坊主网启用 EIP-7702 的代码委托。外部账户可保留地址，借助指定代码获得新的功能。原有 ECDSA 钥匙依然能够批准交易、授权更改委托。仅靠委托不能宣布原钥已经退出。

ERC-4337 提供另一种理解可编程验证的途径。智能账户能按自身逻辑验证用户操作。是否采用后量子签名，取决于实际账户、钱包和验证实现。

## 两份草案回答不同问题

| 提案 | 准备改变的事 | 还不能据此认定的事 |
| --- | --- | --- |
| EIP-8141 | 框架交易让原生交易流程容纳可编程验证 | 每个现有账户都已接纳新钥 |
| EIP-7851 | 允许委托账户按代码永久停用原钥对交易和委托变更的授权 | 应用签名和既有额度都已处理 |

## 怎样读进度

12 月 11 日存档的 Hegotá 清单列有 8141。12 月 17 日执行层会议又将 7851 排定纳入，改变了早先的决定。两项安排来自不同日期的依据。升级计划与主网激活要分开查。第八阶段附页有两份原文的对照。

> **回看金库**　[第 30 讲](30.md)里，管理员 O 的权力来自金库章程。这里的原钥权力来自外部账户的协议规则。它们都需要交代，依据各不相同。
> 

**查读原文**　[Pectra 升级](https://ethereum.org/zh/roadmap/pectra/)　·　[EIP-7702](https://eips.ethereum.org/EIPS/eip-7702)　·　[ERC-4337](https://eips.ethereum.org/EIPS/eip-4337)　·　[EIP-8141](https://eips.ethereum.org/EIPS/eip-8141)　·　[EIP-7851](https://eips.ethereum.org/EIPS/eip-7851)　·　[8141 进展](https://pq.ethereum.org/zh/briefs/eip8141/)　·　[7851 进展](https://pq.ethereum.org/zh/briefs/eip7851/)　·　[8081 存档 c4f09a4f](https://github.com/ethereum/EIPs/blob/c4f09a4fa8e12556072091e93746f3af99767eff/EIPS/eip-8081.md)　·　[ACDE 第 251 次会议决定](https://github.com/ethereum/forkcast/blob/main/public/artifacts/acde/2026-12-17_251/key_decisions.json)

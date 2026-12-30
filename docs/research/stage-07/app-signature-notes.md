---
template: lesson.html
kind: case
---

# 附页 · 应用与签名　账户升级了，旧应用认得出来吗？

两家合作方都说「我们会验签」。甲会询问金库合约是否接受当前签名，乙只用传统签名推得的地址判断。账户换了验证规则，两家收到消息后的决定可能不同。

## 先弄清应用在问谁

| 应用核对方式 | 它实际使用的依据 |
| --- | --- |
| 询问合约 | 采用 ERC-1271 时，账户程序可依据当前权限、时间和签名方案作答 |
| 使用内置功能 | ecRecover 可依据消息摘要和传统签名等信息得到相应地址，应用再与预期地址比较 |
| 自行核对 | 应用或合约有自己的验证逻辑，具体行为要看实现 |

## 两项调整都处在草案阶段

EIP-8151 提议让内置 ecRecover 根据账户代码类型限制何时返回地址。12 月 17 日的执行层会议将它排入 Hegotá 计划，不能据此断言所有自行核对签名的应用也会改变。

EIP-8565 提议允许账户按自己的授权条件，在同一笔交易里为特定签名检查提供认可，交易结束即失效。截至核对日已选作开发网测试。这里的一次认可与长期恢复旧钥的权力不同。

> **回看书店**　就算明天所有旧签名都不再被接受，也要另看已经生效的额度。这里的「恢复地址」只是签名核对中的计算，和[第 33 讲](33.md)的「恢复账户控制」是两件事。
> 

**查读原文**　[ERC-1271](https://eips.ethereum.org/EIPS/eip-1271)　·　[ERC-20](https://eips.ethereum.org/EIPS/eip-20)　·　[ERC-2612](https://eips.ethereum.org/EIPS/eip-2612)　·　[EIP-8151](https://eips.ethereum.org/EIPS/eip-8151)　·　[EIP-8565](https://eips.ethereum.org/EIPS/eip-8565)　·　[8151 进展](https://pq.ethereum.org/zh/briefs/eip8151/)　·　[8565 进展](https://pq.ethereum.org/zh/briefs/eip8565/)　·　[ACDE 第 251 次会议决定](https://github.com/ethereum/forkcast/blob/main/public/artifacts/acde/2026-12-17_251/key_decisions.json)

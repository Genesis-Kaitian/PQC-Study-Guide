---
template: lesson.html
kind: case
---

# 阶段案例　读懂一条真实的 ML-DSA 验签记录

> 暂时把入场券放到一边。美国国家标准与技术研究院在 ACVP 算法验证项目中公布了一批样例。这里读编号为 42 的样例集（vsId）中第 1 组（tgId）的第 1 条（tcId）。输入和预期结果用相同的组号与条目号对应。
> 

## 这一次到底核对了什么

样例采用 ML-DSA-44，接口为 external，模式为 pure。换成日常语言，验证者收到原消息和独立的上下文，按直接消息模式核对。原文件用十六进制表示这些字节，两个字符对应一个字节。

## 按原文件读出的四份输入和一项结果

| 字段 | 记录中的值或长度 | 它的角色 |
| --- | --- | --- |
| pk | 1312 字节 | 本条记录的公钥 |
| message | 7872 字节 | 本次签名所覆盖的消息 |
| context | 243 字节 | 这份样例的用途上下文 |
| signature | 2420 字节 | 应与以上材料相符的签名 |
| testPassed | true，预期通过 | 结果文件给出的判定 |

## 看清这条记录能支持哪个结论

编写讲义时，使用 @noble/post-quantum 0.8.0 的公开验证接口核对这组完整输入，得到通过，与预期相符。四项原始数据相加，1312 + 7872 + 243 + 2420 = 11847 字节，真正属于签名的只有 2420 字节。[第 18 讲](18.md)假设票据上下文为空，这里却有 243 字节。两份材料各有自己的约定。

> **结论**　这次核对说明一个具体实现在这条记录上给出了预期结果。它没有确认公钥持有人的现实身份，也没有说明哪款钱包支持它或一次主网交易要花多少费用。
> 

**下一阶段**　共学会成立了星港金库。一笔奖励从签发到可供公众复核，沿途还有哪些参与者？

**查读原文**　[NIST 样例原文](https://github.com/usnistgov/ACVP-Server/blob/3adf0837732eab0f801b387692b2db2166687208/gen-val/json-files/ML-DSA-sigVer-FIPS204/prompt.json#L1-L21)　·　[NIST 预期结果](https://github.com/usnistgov/ACVP-Server/blob/3adf0837732eab0f801b387692b2db2166687208/gen-val/json-files/ML-DSA-sigVer-FIPS204/expectedResults.json#L1-L14)　·　[NIST · 样例字段](https://pages.nist.gov/ACVP/draft-celi-acvp-ml-dsa.html)　·　[RFC 9881 附录 B](https://www.rfc-editor.org/rfc/rfc9881.html#appendix-B)　·　[RFC 9909 附录 B](https://www.rfc-editor.org/rfc/rfc9909.html#appendix-B)

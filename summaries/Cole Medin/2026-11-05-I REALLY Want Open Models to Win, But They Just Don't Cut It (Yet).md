# I REALLY Want Open Models to Win, But They Just Don't Cut It (Yet)

- 视频链接：https://www.youtube.com/watch?v=RYIV5E2Xq60
- 频道：Cole Medin
- 发布日期：2026-11-05
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/RYIV5E2Xq60.txt](../../txt/RYIV5E2Xq60.txt)

## 一句话概述
Cole 用同一款游戏在 Claude、GPT 与 Kimi（开源）三套"软件工厂"上做对照实验，说明开源模型在短任务上与闭源持平，但长流程、多规则的 Agent 编码中会"注意力不足"而反而更贵，建议"闭源规划/评审 + 开源当执行主力"的混合模式。

## 核心要点
1. **基准与现实的落差**：Kimi K3.1 Pro 在 Terminal Bench 4.0 等基准上追平甚至超过 GPT-6 Astra / Opus 5.5，但在 Terminal Bench Science、Frontier Code 2.0 等长程任务基准上差距很大。
2. **短任务开源不输**：企业自动化、单步 agent 任务中开源模型质量相当而更便宜（引述研究称 9/10 的工作流步骤开源可胜任，成本约为 Haiku 5.5 的四分之一，且可本地部署保护数据）。
3. **长任务是短板**：开源模型难以同时关注所有规则与上下文，会忘记"PRD 只读"之类的基本规则，不断被 review 打回。
4. **对照实验（Northstar 游戏，12 张 ticket）**：Claude 12/12 完成约 14 小时、$255、约 $21/ticket；GPT 11/12 约两倍时长、$635、$63/ticket；Kimi 44 小时只完成 5/12、$180、约 $36/ticket，且每张 ticket 要人工介入多次。
5. **盲评代码质量**：Claude 8/10、GPT 7/10、Kimi 6/10。
6. **便宜 ≠ 每任务更便宜**：反复迭代让开源模型总成本反而更高。
7. **前沿模型也非完美**：长程研究中 GPT 约 41.6% vs Kimi K3 22.1%，说明仍需 harness engineering。
8. **解法：混合模型"三明治"**：Opus 做规划与评审，Kimi 做实现（消耗 token 最多的部分）。对照测试中结果质量相当，复杂任务成本低于全程 Opus 的一半以上。关键是强模型把上下文与规则压进计划文档。

## 提到的工具/链接
- Kimi K3.1 Pro、GLM、Qwen、DeepSeek；Claude Opus 5.5 / Sonnet 5.5；GPT-6 Astra / 6.1
- Cole 的 AI software factory、Archon
- TripleTen（赞助，面向资深工程师的 AI 系统工程课程）

## 是否值得细看
值得。实验数据具体，混合模型思路对控制成本有参考价值；注意样本只有一个应用，作者也承认。

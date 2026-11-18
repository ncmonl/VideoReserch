# 5 Types of AI Software Factories Clearly Explained

- 视频链接：https://www.youtube.com/watch?v=r5iPi8RL7A8
- 频道：Cole Medin
- 发布日期：2026-11-16
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/r5iPi8RL7A8.txt](../../txt/r5iPi8RL7A8.txt)

## 一句话概述
Cole Medin 梳理了 5 种 AI 软件工厂（Dark / Fleet / PR / Release / Self-improving），按"人工介入程度"与"测试能否证明结果正确"两个维度比较利弊，并推荐"Release Factory"作为自主性与可控性的最佳平衡。

## 核心要点
1. **软件工厂 = 编码 Agent 的下一级自主性**：不再逐个 ticket 陪着 Agent，而是让 Agent 批量处理一组 issue（依赖映射、并行构建、构建循环、部署到 staging）。人不是被移出，而是集中在前期规划和后期验证——这两处才是现在的瓶颈。
2. **Dark Factory（暗工厂）**：输入模糊需求，全流程规划、构建、评审、合并直至上线，无人参与。作者认为永远无法完全实现：意图不可能 100% 准确传达，与模型多强无关。他今年做过公开实验，效果尚可但总有细节偏离。适合做 PoC/原型。
3. **Fleet Factory（舰队工厂）**：机制与 Dark Factory 相同，但只用于目标清晰、可自动验证的任务：迁移、重构、维护。Spotify 的 Honk 已合并 250 万+ 自动维护 PR；Airbnb 6 周迁移 3,500 个测试文件；Bun 从 Zig 重写到 Rust 也属此类。
4. **"人工介入 vs 测试可证明性"图**：Y 轴是人工介入量，X 轴是 Agent 测试能否证明工作正确。工厂应沿对角线运行；左上（不审查且需要判断）是危险区，右下是效率浪费。该图解释了业界"能给 Agent 更多自主权"与"不能"两派的分歧（如 METR 研究称约一半通过测试的 Agent PR 不会被维护者合并）。
5. **PR Factory**：逐个 issue 处理，每个 PR 都人工审查。最可靠、最适合入门、验证核心构建循环，但人仍是瓶颈（Stripe Minions、Matt Pocock 的开源核心属于此类）。
6. **Release Factory（作者推荐）**：与 Agent 深度规划出 PRD，打包 10–20 个 ticket 成一个"work order"（不是整个 epic，不是回到瀑布）；工厂自动拆 issue、做依赖映射、并行跑构建循环；合并到一个分支部署 staging，人只审"一个合并 PR + staging 环境"，发现问题就作为新 issue 回灌，满意后签字上线。
7. **工厂内部结构与行业共识**：始终先有 spec；ticket 是核心单元；每一步使用全新 Agent 会话（规划/实现/验证分离，避免上下文膨胀）；构建者不给自己打分，独立 Agent 负责评审和像用户一样测试 App；另有轻量"管理者 Agent"监控各循环是否冲突/阻塞。
8. **Self-Improving Factory**：在 Release Factory 之上接入生产信号（LangFuse、PostHog、Sentry 等），分诊后自动创建 issue 回灌工厂——"真实使用变成下一个工作"。作者仍在研究阶段。
9. **可灵活调节人工介入**：同一套 Release Factory 可按需改成每项一个 PR（关键业务），或关闭 staging 直接上线（清理/迁移类任务）。
10. **选型总结**：PoC → Dark；目标明确可测 → Fleet；极高可靠性或入门 → PR；通用平衡 → Release；要与生产数据联动 → Self-improving。

## 提到的工具/链接
- 作者开源的 AI Software Factory：https://github.com/coleam00/ai-software-factory
- Dynamous AI Software Factory 训练营（12 月 2 日）：https://dynamous.ai/ai-software-factory-bootcamp
- 赞助商 LangChain / LangSmith（managed agents、Engine、Context Hub、agent server）
- Spotify Honk、Stripe Minions、Matt Pocock / Eric 的开源工厂、PostHog 自改进循环文章
- 生产信号平台：LangFuse、PostHog、Sentry
- 案例：Airbnb 测试文件迁移、Bun Zig→Rust 重写、METR 关于 Agent PR 合并率的研究

## 是否值得细看
**值得，推荐观看（约 20 分钟）。** 概念框架清晰，"人工介入 vs 可验证性"图和 Release Factory 流程对设计自己的 Agent 工作流很有参考价值。前 10 分钟与 13:36–16:31（工厂内部结构与行业共识）最有价值；赞助商段落（4:57–6:18）可跳过。若已熟悉 Agent 工作流，可只看 Release Factory 部分并查看其开源仓库。

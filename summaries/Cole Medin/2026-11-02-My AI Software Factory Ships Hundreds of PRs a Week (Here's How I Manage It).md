# My AI Software Factory Ships Hundreds of PRs a Week (Here's How I Manage It)

- 视频链接：https://www.youtube.com/watch?v=YHKuUjicB3M
- 频道：Cole Medin
- 发布日期：2026-11-02
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/YHKuUjicB3M.txt](../../txt/YHKuUjicB3M.txt)

## 一句话概述
Cole 展示他为 AI 软件工厂做的 "Mission Control" 仪表盘（Archon + Neon Postgres + 实时查询），用来可视化流程、记录决策、观察每一轮 lap 并处理需要人拍板的事项，类似 dev log。

## 核心要点
1. **纯"暗工厂"不够用**：年初的全自治版本（PRD 直接到合并）只适合原型，现已加回人工介入，只在最少的关键决策点向人汇报。
2. **工厂需要控制面板**：依赖映射、并行、应用验证、staging、人工检查点等复杂度高，用仪表盘比只看 GitHub issue/PR 更易管理；业界做大规模工厂的公司最终都会做类似面板。
3. **主页**：整个工厂流程与每个 skill 的可视化，方便理解如何演进。
4. **关键决策记录与版本对比**：记录改进工厂的决策与正在测试的想法，每个版本对应源码提交，可对比两版的工作流、步骤、prompt 差异。
5. **健康度与运行管理**：失败原因分类（如两次是 Claude Code 限额，21 次是工作流本身问题）；按工厂查看 ticket、进行中的 lap、复杂度（流程会按复杂度动态调整）。
6. **Scorecard 与测试**：当前版本跑了多少 lap、合并数、时长；回归/功能测试场景及成功率；基于 Neon 分支的 rewind 可回滚到旧版工厂。
7. **Owner 决策**：以前靠 GitHub @ 提及，现在集中在面板里处理阻塞和问题。
8. **架构**：所有 Agent 都通过 Archon 工作流执行（SDLC pack），每个 turn、工具调用、决策都存入 Neon Postgres 便于审计复盘；GitHub webhook 触发 Neon Functions 统一入库；Neon Realtime（公测）让 SQL 查询实时更新面板。
9. **飞轮**：面板本身也由软件工厂构建，工厂变好面板就变好；整套工厂将开源。

## 提到的工具/链接
- Archon（开源 harness builder）及其 SDLC workflow pack
- Neon（Postgres、Functions、Realtime、分支回滚）
- GitHub issues/PR webhook
- Victor（赞助，Slack/Teams 里的共享 AI 员工，可起草议程、转 Jira 任务）

## 是否值得细看
对做软件工厂/Agent 编排的人值得看，可借鉴面板结构与"决策入库 + 实时观察"思路；内容较松散，泛读即可，若只关注日常编码技巧可略过。

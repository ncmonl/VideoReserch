# I don't prompt agents anymore...

- 视频链接：https://www.youtube.com/watch?v=_9OT25ZvrWs
- 频道：AI Jason
- 发布日期：2026-08-25
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/_9OT25ZvrWs.txt](../../txt/_9OT25ZvrWs.txt)

## 一句话概述
澄清最近热议的“graph engineer”：区分控制图、知识图、“循环的图”三种概念，重点讲“控制图”（SOP 化的 agent 工作流），并给出两种落地方式——把 LLM 当图（skill + 脚本）与把代码当图（dynamic workflow）。

## 核心要点
1. “graph”被混用成三件事：①控制图（LangGraph、dynamic workflow、文本 SOP，用来提高 agent 可靠性，也是 Peter 推文所指）；②知识图（与 Andrew Ng 的 agentic 知识图课程相关，是检索/记忆的另一回事）；③“循环的图”（graph of loops，来自 Cursor，多个循环如何互相配合并持续改进，目前基本没有成熟答案）。
2. 趋势：人从“提示 agent”转为“触发器/其他 agent 来提示 agent”。两种模式：循环（时间/目标/事件触发）与 orchestrator 模式（Claude Code 作者 Boris 称自己主要和一个 Claude 说话，由它去指挥其他 Claude，夜间可跑几千个 agent）。
3. 人退后一层之后，可靠性成为关键，至少要给代码库配置 verifier（验证器），作者的 setup-verifier skill 在其 GitHub 仓库。
4. 控制图三要素：节点（动作）、边（下一步）、状态（节点间传递的数据）；新意在于“节点”可以是一个 agent。例子：/goal（agent 循环 + stop hook 判断是否达成）、Karpathy 的 auto-research（program.md + 改 train.py + 看指标保留/回滚，仅靠提示词就实现了循环）、deep research（规划 → 扇出子 agent → 审查）。
5. 两种实现：代码即图（Claude Code 的 dynamic workflow、Codex code mode、LangGraph）与 LLM 即图（把 SOP 写成文本/JSON/mermaid，做成 skill，由 agent 借助 bash、子 agent、团队协议、hooks 执行）。
6. 设计原则：①自检效果差，所以 verifier 要单独成节点，复杂任务要有专门的 planner；同时考虑哪些可并行、哪些可用强/弱模型；②能用代码就用代码（数据拉取、起 dev server、端到端测试）；③明确每个节点的输入输出；④状态用一个 markdown 加 append-only 日志，让各 agent 快速掌握进度。
7. 实例（LLM 即图）：每日“坏设计”分诊——先用启发式脚本筛候选，确定性问题直接入列表，其余扇出子 agent 做截图对比与视觉判断（按固定 schema 输出），主 agent 排名后发布当日清单，用于补充评测集。
8. 实例（代码即图）：“ship change”工作流用 JS 的 agent()/pipeline()/parallel() 组合，三阶段：实现 → 验证 → 通过后简化并提 PR；每个 agent 用 schema 约束输出，下一步提示词引用上一步结果。开源项目 dynamic-workflow 可让每个节点用不同 agent。作者多数情况选 LLM 即图，因为 dynamic workflow 每次是新会话、无法续接；任务特别大才选代码即图。

## 提到的工具/链接
- LangGraph、Claude Code dynamic workflow / /goal / hooks、Codex code mode、Karpathy auto-research、setup-verifier skill（AI Builder Club GitHub）、HubSpot 的免费 Claude Code Playbook（赞助）、Super Design AGI 仓库

## 是否值得细看
值得。概念梳理清楚，两种实现方式的取舍与设计原则（节点划分、代码化确定步骤、schema 输出、状态文件）可直接用于自己的 agent 工作流。前 5 分钟含赞助口播可略过。约 20 分钟。

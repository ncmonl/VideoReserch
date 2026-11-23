# Watch me ship a 21,000-line feature with mattpocock/skills

- 视频链接：https://www.youtube.com/watch?v=jVBlkOF8sHk
- 频道：Matt Pocock
- 发布日期：2026-11-18
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/jVBlkOF8sHk.txt](../../txt/jVBlkOF8sHk.txt)

## 一句话概述
Matt 在自己的 course-video-manager 里完整演示一次真实开发：用 grill-with-docs 围绕领域语言对齐需求、prototype 选方案、to-spec/to-tickets 后 AFK 实现 2.1 万行 PR，再拆成 stacked PR 人工评审，最后用 retro skill 把评审意见转化为对系统的改进。

## 核心要点
1. **起点决策树**：按"最终 diff 的大小"选工具——很小就直接一把梭；较大用 grill-with-docs；如果发现比预想的大，再转 Wayfinder。他倾向先 grill，避免 Wayfinder 的额外开销。
2. **提示要给"为什么"**：描述痛点而不是指定做法，agent 更能发挥创造力；他还用口述（Whisper Flow）输入。
3. **领域语言是核心**：约 560 行的 `glossary.md` 是他的"骄傲"，grill 过程中不断在术语表里定位新功能。他用"场景测试"表格比较 "thumbnail diagram / thumbnail diagram snapshot / thumbnail scene" 等候选命名，最后选了 thumbnail diagram，并用 ADR 说明它"是 diagram 又不完全是"。术语确定后，数据模型、表名、模块边界也随之确定。
4. **ADR 与 Chesterton's fence**：agent 读旧的 ADR（如 ADR-003）来理解既有决策的原因；新增 ADR 的标准是"反直觉、有真实取舍"，Matt 不喜欢 agent 擅自写 ADR，要求在 grill 中由人决定。他也会用"接下来一次只问一个问题"来聚焦关键决策，用户始终掌握对话主导权。
5. **多原型并行**：grill 中途子 agent 后台生成三个编辑界面变体；Matt 看后选 A（带"幽灵脸"效果），再迭代把它放进真实页面，加入 command palette、搜索插入图表、预览等；agent 还自行复现并排查了导出中的白边（实为 Windows 125% 缩放导致）。
6. **to-spec + to-tickets + implement-spec**：把 grill 结果压缩成 GitHub spec（约 47 条用户故事）和 9 个子 ticket，随后 compact，再 AFK 运行 implement-spec 并行实现，约 45–60 分钟产出 2.1 万行 PR，内含自动 code review（发现 1 个硬违规和若干范围蔓延）。理念：实现阶段尽量不给 agent 决策空间，决策越多越容易选错。
7. **拆 PR 评审**：让 agent 用 stacked diffs 把大 PR 拆成 7 个，"两道可逆门（two-way door）+ 一道不可逆门（one-way door）"，并用 feature flag 在最后一步打开；只有涉及数据库 schema 的迁移 PR 是必须人工评审的。Matt 的评审关注点不止代码，更是"产生这段代码的系统"：反对大段注释、滥用 `as`、交叉类型（应 interface extends）、useSearchParams 魔法字符串、裸 fetch 等。
8. **retro skill**：读取约 30 个 session 日志加 12 条评审评论，给出排序后的改进清单——把偏好变成可逐步收紧的 lint 规则（ratchet）、修正仍在教错误模式的文档、提 issue 改进 skills（prototype 代码被直接复制、code review 单 agent 覆盖不了大 diff、implement-spec 过早创建 merger 等）；其中"注释审计"发现 18% 新代码是注释，约 940 行可删、18 处注释其实对应 workaround，应改设计或写成 ADR。
9. **context 观点**：smart zone/dumb zone 更像成本与质量优化问题，而非幻觉阈值；超大 context 每轮重算很贵；compact 在"对话已转成文档"之后几乎是安全的。
10. **自我定位**：他的价值在前期对齐（grilling、原型）和后期技术把关（retro、编码规范、品味 QA），中间交给 AFK agent。

## 提到的工具/链接
- Claude Code（Opus 5.5，中等 effort）、mattpocock/skills（grill-with-docs、prototype、to-spec、to-tickets、implement-spec、code-review、retro、verify-cvm）
- TLDraw、GitHub CLI / GitHub issues、feature flag、stacked diffs、reducer 模式
- course-video-manager（CVM）仓库、glossary.md / ADR、Whisper Flow
- Dex Horthy 的 smart zone/dumb zone 概念
- AI Coding Crash Course
- 值得细看程度：**强烈推荐**——约 70 分钟的真实开发全流程，对想学习 AI 辅助开发中"领域建模 + 评审反哺系统"的人很有价值；时间紧可重点看 grill 的命名讨论、PR 评审和 retro 三段。

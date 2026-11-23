# /wayfinder: Nothing is too big to plan anymore

- 视频链接：https://www.youtube.com/watch?v=F3lL98Pj90o
- 频道：Matt Pocock
- 发布日期：2026-07-30
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/F3lL98Pj90o.txt](../../txt/F3lL98Pj90o.txt)

## 一句话概述
介绍 Matt 新 skill `/wayfinder`：把"迷雾中"的大型工作拆成一张由多个决策 ticket 组成的地图，跨多个 agent session 逐步消除迷雾，最终产出 spec 或直接实现。

## 核心要点
1. **解决的问题**：`grill-me` / `grill-with-docs` 受限于单个 session 和 context 的"智能区"，导致人会为了迁就 AI 而缩小野心；Wayfinder 不设这个上限。
2. **地图模型**：起点（模糊想法）→ 终点（destination）；中间是 frontier（当前可以决策的 ticket）和 fog（还依赖其他决策、暂时无法决定的部分）。完成一个 ticket 后看 frontier 如何推进。
3. **存储在 issue tracker 里**：一张主 map issue，下挂多个子 issue（决策 ticket）；ticket 解决后结论会写回父 map。与 issue tracker 无关，GitHub / Linear / Jira 均可通过 setup 配置。
4. **四种 ticket 类型**：research（子 agent 调研后回报）、prototype（复用 `/prototype`，高保真反馈，防止变成瀑布式规划）、grilling（讨论某个具体决策）、task（现实世界要做的事，如联系公司、勘察）。ticket 之间有阻塞关系。
5. **用法**：先 `wayfinder <描述>` 确定终点（如"要一份可构建的 spec"）并生成地图，之后对每个 ticket 再调用 `wayfinder <ticket URL>`，各自开新 session；Matt 还用 handoff skill 自动生成提示词并拉起子 agent。
6. **产出接入原有流程**：map 完成后 `to-spec` → `to-tickets` → 逐个实现 → code review。Wayfinder 取代的是 grill-with-docs 的位置。spec 链接回原始决策 ticket，agent 困惑时可查一手来源，弥补了"spec 只是会议摘要"的弱点。
7. **FAQ**：能在单 session 规划完的工作不需要它（只用于有"迷雾"的情况）；这不是 SDD——spec 只是多 session 工作的"终点文档"，实现后即关闭删除，不会持续维护。
8. **非编程用途**：Matt 用它规划自家花园办公室（勘察、联系承建商等）、做课程规划。

## 提到的工具/链接
- mattpocock/skills 仓库（wayfinder、prototype、grill-with-docs、to-spec、to-tickets）
- GitHub issues（演示用）、course-video-manager（CVM）仓库
- AI Hero 的 7 课免费课程 "AI skills for real engineers"
- 值得细看程度：**值得看**——对做大型、不确定性高的任务的人很有启发；小任务无需使用。

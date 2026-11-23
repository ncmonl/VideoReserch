# Don't waste time on specs: /prototype instead

- 视频链接：https://www.youtube.com/watch?v=n0VhIVtviC0
- 频道：Matt Pocock
- 发布日期：2026-07-23
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/n0VhIVtviC0.txt](../../txt/n0VhIVtviC0.txt)

## 一句话概述
反对在 AI 编码中过度投入 spec/plan mode，主张用 `/prototype` skill 生成一次性原型来回答"怎么长、怎么表现"这类问题，在更高保真度上做讨论。

## 核心要点
1. **批评**：很多人以为把 spec 写到极致就能得到完美输出，却忘了可以直接写代码；原型和 spike 自 Agile 时代就有，现在却没人做了。
2. **原型的定义**：用来回答一个问题的一次性代码。代码生产成本大幅下降，原型从未如此便宜。
3. **保真度（fidelity）概念**：简单问题（弹窗有取消/确认按钮）靠讨论即可；涉及数据展示、交互行为、状态模型等问题，必须提高保真度。他希望更多讨论发生在高保真层面。
4. **在 Wayfinder 里的位置**：ticket 类型默认是 grilling；当"应该怎么看/怎么表现"是关键问题时，升级为 prototype ticket。
5. **演示**：给基于 TLDraw 的图表应用做"搜索旧图表"功能，prototype 生成 A/B/C 三种方案并在界面底部切换，每种体现不同设计决策；对比后发现各有优缺点（A 的搜索框、C 的布局），再给反馈生成合并的 D 版本。整个过程约 10 万 token，随后用 compact 保留原型上下文继续迭代。
6. **原型直接接入真实页面**而非单独路由，更能反映真实效果；成品放在一次性分支，后续实现 agent 可直接参考甚至复制前端代码，并在实现后删除原型代码。
7. **不只是 UI**：逻辑原型可以是"小型交互式终端应用，用来推演难以在纸上推理的状态机"；skill 内有 UI 和 logic 两个分支的参考文档。
8. **结论**：从"讨论+spec"跳到生产代码的跨度太大，有可运行原型则转生产很简单；agent 做出非预期结果往往是因为讨论保真度不够。

## 提到的工具/链接
- mattpocock/skills 中的 prototype、wayfinder skills
- TLDraw、Claude Code
- 书籍 *Shape Up*（Ryan Singer，免费在线）
- 值得细看程度：**可选**——核心观点清晰，看完摘要即可；想看 A/B/C 原型迭代实战可看视频中段演示。

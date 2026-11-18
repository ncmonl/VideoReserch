# GPT 6 + Hyperframe = Crazy combo for expert-level videos

- 视频链接：https://www.youtube.com/watch?v=8pRe7kkPi6g
- 频道：AI Jason
- 发布日期：2026-09-23
- 字幕：en-orig（原语言自动字幕；字幕在讲到给视频配乐处截断，末尾部分缺失）
- 文字稿：[txt/8pRe7kkPi6g.txt](../../txt/8pRe7kkPi6g.txt)
- 备注：含 HubSpot 赞助（免费 Claude Code Playbook）

## 一句话概述
AI Jason 演示如何用 Hyperframe（HTML/CSS/JS 视频框架）加 GPT-6 Astra（或 Fable）从零做出非 PPT 感的专业产品发布视频：先定故事线，再分镜草图逐帧反馈，然后按 composition 逐个精修，约 1.5 小时得到成片。

## 核心要点
1. **能力示例**：把一段 YouTube 视频喂给 Astra + Hyperframe，一次提示约 32 分钟就能像素级复刻；他用 Fable/Astra + Hyperframe 做的产品发布视频累计超 100 万播放，Fable 5.1 发布当天 4 小时内做完发布视频+落地页，获 10 万+推特浏览。
2. **为什么 HTML 适合模型**：传统剪辑软件（After Effects）基于图层/关键帧，模型难理解；JSON/XML 描述也不利于"看见某一帧"。Hyperframe 用带 composition id、起始时间、时长的 HTML 描述时间线，用 JS（如 GSAP）驱动动画，模型可以写正常 HTML/CSS，还能抓取任意时刻的画面。Remotion 则基于 React+CSS；作者感觉模型在 HTML 里更自由。
3. **Skills**：必装 hyperframes core（及 CLI、animations、keyframes 相关）；Hyperframes registry（视图/动画组件库）；以及按场景加载的技能，如产品发布视频、无脸讲解、音乐转视频、PR 转视频、网站转视频（对 uber.com 一条提示 21 分钟出成片，但仍像 PPT）。
4. **工作流（做 Track 的 Codex 插件发布视频）**：先给目标，让 Agent 提故事线文字稿 → 补充核心卖点（按量计费无订阅、2800+ 数据/工具、people search 基准第一、手机号 $0.044、waterfall 匹配最低价、结尾标语"open router for data and tools"）→ 生成分镜 storyboard，逐帧给布局与文案反馈（可用按钮复制反馈，保存在 `frame comments.json`）→ 批准后生成动画。
5. **精修心法**：一次只让模型聚焦 1–2 个 composition，先把前两个场景做到像素级（如复刻真实 Codex Mac App UI，截图丢进对话，加 Screen Studio 风背景和相机放大），再让它把同样的 UI 处理套用到后续场景；每次反馈尽量少量；不要写太多文字，注意力有限，简化画面；开头用"Apple/Nike 广告式"大字、相机运动；展示真实 logo（用 Lobehub 开源 logo 包）、头像、柱状图对比（Claude 43% → Claude+Track 78%）；细节如邮件列显示不同 vendor 以体现 waterfall。
6. **可复用**：所有往期发布视频都是文件夹里的 compositions HTML，可指引 Agent 复用旧场景；顺序调整容易。
7. **Claude Code Playbook（赞助）**：HubSpot 联合出品的免费手册，涵盖 prompting 原则、AGENTS.md/CLAUDE.md 结构、hooks/护栏、长任务状态管理、并行会话、降低 70% API 成本的技巧（链接在描述中）。
8. 字幕在最后加配乐（Hyperframe 自带较大的音乐库）处结束，收尾内容缺失。

## 提到的工具/链接
- Hyperframe（HeyGen 的 HTML 视频框架）、Remotion
- GPT-6 Astra、Fable 5.1、Codex、Claude Code
- GSAP、Lobehub（开源 AI logo 包，字幕写作 "loop hub"）
- Screen Studio 风格、Track（作者的产品）
- HubSpot 免费 Claude Code Playbook

## 是否值得细看
值得细看。做产品发布/营销视频的人可以直接借鉴"故事线 → 分镜反馈 → 逐 composition 精修"的流程和提示写法；中段的反馈示例最有价值。

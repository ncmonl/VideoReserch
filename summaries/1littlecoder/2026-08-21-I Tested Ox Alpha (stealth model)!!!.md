# I Tested Ox Alpha (stealth model)!!!

- 视频链接：https://www.youtube.com/watch?v=3INNP9KXxp4
- 频道：1littlecoder
- 发布日期：2026-08-21
- 字幕：en-orig（原语言自动字幕，已完整获取）
- 文字稿：[txt/3INNP9KXxp4.txt](../../txt/3INNP9KXxp4.txt)
- 备注：本视频发布时模型身份尚未确认；同频道另一期《Ox Alpha is GLM 5.3 Flash!!!》已证实其为 GLM 5.3 Flash。

## 一句话概述
博主实测在 OpenCode、OpenRouter 上限时免费的隐身模型 Ox Alpha（1M 上下文、多模态、零数据留存），生成 SVG、网页和 3D 弩炮游戏的效果出色，但推理很重、速度慢、易过载，社区推测为智谱 GLM 系列的未发布模型。

## 核心要点
1. **背景**：OpenCode 宣布 Ox Alpha 是隐身模型，当周免费；1M 上下文、支持图像输入、ZDR（零数据留存，不同于常见的"免费=收集轨迹"）、声称日处理容量 100 万亿 token。OpenRouter 描述其面向高效编码、持续 Agent 工作。
2. **传闻基准**：Ben Davis 在 Deep Sweep 上测得约 80%，对比 GPT 5.6 Sol 52%、Fable 5 65%；博主对方差存疑，也不认为它真达到 Fable 5 水平。
3. **身份推测**：从文本编码器、架构调试和中文政治敏感问题的回避方式看，是中国模型，GLM 家族（Pliny 称 5.4 或 6 系列）。
4. **实测表现**：同一提示"海豚骑自行车拿手机 vlog 的动画 SVG"，Ox Alpha 的结果明显优于 NVIDIA Nemotron 3 Ultra（含音乐图标、转动车轮、移动道路云朵），但 token 用量约 16.9k vs 8.3k，思考很重。
5. **其他测试**：低思考设定下的冥想工作室网站（柔和配色、kinetic typography 满足）；Xbox 手柄 SVG 做得细致；在 OpenCode 中生成了带音效和 3D 场景的"弩炮"游戏（树木、草地、堡垒、鸟都不错），但耗时长，可能受平台负载影响。
6. **缺点**：非常慢、经常过载、有时要等很久；思考 token 多（提示里需要明确要求 minimal thinking）。
7. **使用方式**：OpenCode 里 `/models` 搜 "Alpha"（Open Code Zen 无限免费）；也可 OpenRouter 获取 API key 或直接在 chat 中免费使用；或通过 Cline（VS Code 插件）。博主认为直接用 OpenCode 体验最好。

## 提到的工具/链接
- OpenCode（Open Code Zen）、OpenRouter、Cline
- NVIDIA Nemotron 3 Ultra（对比）
- Deep Sweep 基准（Ben Davis 的测试）

## 是否值得细看
可略看。模型身份已在同频道后续视频揭晓，建议直接看《Ox Alpha is GLM 5.3 Flash》；本期只有想看实测样例（SVG、3D 游戏）及免费试用步骤时才值得看。

# Save your token cost with Gemini 3.7 Flash!!!

- 视频链接：https://www.youtube.com/watch?v=BOTJ0iXda-4
- 频道：1littlecoder
- 发布日期：2026-08-14
- 字幕：en-orig（原语言自动字幕，已完整获取）
- 文字稿：[txt/BOTJ0iXda-4.txt](../../txt/BOTJ0iXda-4.txt)

## 一句话概述
博主测试刚发布的 Gemini 3.7 Flash，认为它是适合生产环境降本的 Agent 型模型：基准比 3.6 Flash 提升约 10–15%，价格不变，并用图片转 HTML、Odyssey 3D 游戏、字体排印作品集和 3D 产品页等任务验证了实际可用性。

## 核心要点
1. **定位与进步**：Google 把它定位为"Agent 模型"；相较 Gemini 3.6 Flash 在 Agent 类基准上提升 10–15%，如 Frontier Code 约高 10 个百分点；博主认为它应与 GPT 5.6 Luna、Haiku 一类比较，而非 Terra 或 Sonnet 5，虽然 Google 敢于拿 Sonnet 5 对比，基准不可全信。
2. **价格**：与 3.6 Flash 同价——输入约 $0.75、输出约 $3.75（每百万 token，未计缓存），明显比 GPT 5.6 Terra 和 Claude Sonnet 5 便宜；只有 Grok 在性价比上仍强。
3. **多模态/文档**：在 Google AI Studio Playground 里把表格图片转成可用 HTML，OCR 准确（包括"-"空值）、速度很快，用的是公共端点。博主一直推荐 Flash 系列做视频/音频处理。
4. **Cursor 里做编码测试**：同样的"Odyssey 3D 游戏"提示——Gemini 3.7 Flash 开箱即用无报错，有船、船员、相机模式，但物理差（船能上岸）、海洋效果不如 Kimi K3（博主视为接近 Opus 的开放模型）。
5. **设计类任务**：用 Halmark skill 做"实验排版师作品集"，让模型自己做选择时效果比人给选项更好；参数化排版互动页面可用。
6. **最亮眼的一项**：根据链接中的 OpenAI Codex Micro（与 Workloud 合作的设备）图片，一次生成可 360° 旋转、按钮可点、带遥测文案的 three.js 落地页，虽有"AI 生成感"，但质量出乎意料。
7. **结论**：不是顶级模型，但对企业大量场景（降本、批量、多模态）是常用选择；博主询问观众是否想看 Sonnet 5 vs Flash 3.7 对比。

## 提到的工具/链接
- Google AI Studio（Playground）、Cursor
- three.js、Halmark skill
- 对比模型：Gemini 3.6 Flash、GPT 5.6 Luna/Terra/Sol、Claude Sonnet 5、Kimi K3、Grok、Opus
- OpenAI Codex Micro（展示用的实体设备）

## 是否值得细看
值得快速看。若在选型生产用的低成本 Agent/多模态模型，可看价格与基准部分及实测 Demo；其余可跳过。

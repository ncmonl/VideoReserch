# This Skill Turns Claude Code Into an Expert Video Editor (I'm Giving It Away)

- 视频链接：https://www.youtube.com/watch?v=a90pZ1DSyls
- 频道：Cole Medin
- 发布日期：2026-11-19
- 字幕：youtube-transcript-api 获取的英文原语言自动生成字幕（lang=en，kind=asr，非翻译轨道）；yt-dlp 的 en-orig 轨道不存在，故未保存 vtt，仅有 txt
- 文字稿：[txt/a90pZ1DSyls.txt](../../txt/a90pZ1DSyls.txt)

## 一句话概述

Cole Medin 开源了自己用来剪辑全部视频的 `edit-video` skill，让 Claude Code 等编程 agent 借助一组辅助脚本，把一堆原始素材自动剪成可发布的成片。

## 核心要点

1. **解决"最后 10%"的问题**：不用 skill，直接把素材丢给 agent 也能完成约 90%，但剩下的细节反复迭代很耗时间。这个 skill 把几个月里踩过的坑固化下来，作者称自己不再需要雇剪辑师（适合讲解、教学类内容，不适合特效很重的内容）。
2. **脚本驱动的核心流程**：转写（逐词时间戳）→ 去掉重拍 → 剪掉静音、气口、重复词 → 拼接 → 润色（转场、动画）→ 导出并校验。agent 是总指挥，各脚本是它的"感官"，返回数据后由 agent 做取舍决策。
3. **按内容类型组合步骤**：SKILL.md 开头有一张表，列出口播、屏幕加人脸小窗、带动画插入的 B-roll、短视频、课程和长讲座等类型各自需要哪些步骤，其中 1-5 步是固定核心。素材描述不够具体时，agent 会先追问。
4. **自动校验**：导出后重新转写成片，与源文字稿逐词比对，确认剪切点没错。这些脚本是作者的 second brain 自己写出来的内部工具，可读性一般。
5. **两个最该自定义的地方**：`references/lessons.md`（自然语言记录小问题和规则，随使用不断累积）和 `brand.json`（动画用的品牌色）。表格里的内容类型和步骤也可以按需增改。
6. **完整版流水线（OpenRouter，可选）**：纯本地方案（本地 Whisper 转写）就能跑。核心 LLM 有四样做不到的事：听不到语音、看不了视频、不会生图、不能克隆声音。完整版通过 OpenRouter 补上：ElevenLabs Scribe 转写、Gemini 看视频审片、图像模型做缩略图、Fish Audio 克隆声音。调用时说"用完整流水线"即可触发。作者一期完整剪辑只花约 2.71 美元（视频为 OpenRouter 赞助）。
7. **演示的实际修复案例**：
   - 检测并修补口误处的磕绊。
   - 转场从生硬硬切改成带音效的平滑过渡。
   - 自我迭代修复片段开头或结尾被切在句子中间的问题。
   - Gemini 审片发现 CPU 过载造成的轻微音频卡顿，并修复。
   - 声音克隆把口误的"70%"改成"75%"，花费仅几美分，缺点是口型会略微对不上。
8. **周边产出**：同一个 skill 还能生成缩略图原型（多个生图模型批量试）和从长视频切出带动画的竖版短视频（演示了 3 条 Fable 5.2 的短视频）。

## 提到的工具/链接

- edit-video skill（免费开源）：https://github.com/coleam00/skills/tree/main/.claude/skills/edit-video
- 作者的全部 skills 仓库：https://github.com/coleam00/skills
- OpenRouter（赞助方，一个 key 调用多种多模态模型）：https://openrouter.plug.dev/colemedin-youtube-drop-in
- 视频中提到的模型：Whisper（本地转写）、ElevenLabs Scribe v2、Gemini（看视频）、Fish Audio 2.1 Pro（声音克隆）、Gemini 3 Pro / GPT Image 2 / Seedream / Flux（生图）
- Dynamous AI Software Factory bootcamp（12 月 2 日直播）：https://dynamous.ai/ai-software-factory-bootcamp

**是否值得细看**：如果你自己做 YouTube、演示或课程视频，并且在用 Claude Code 之类的 agent，值得看。前 11 分钟讲清流水线和自定义点，12 分钟之后的案例演示可以按需跳着看。不剪视频的人，可以只借鉴"脚本给 agent 提供感知 + lessons.md 累积经验"这套 skill 设计思路。

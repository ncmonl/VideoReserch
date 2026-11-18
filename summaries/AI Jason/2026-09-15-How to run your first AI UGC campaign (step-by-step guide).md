# How to run your first AI UGC campaign (step-by-step guide)

- 视频链接：https://www.youtube.com/watch?v=GkGufbIVVC8
- 频道：AI Jason
- 发布日期：2026-09-15
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/GkGufbIVVC8.txt](../../txt/GkGufbIVVC8.txt)

## 一句话概述
用 Claude Code/Codex + track 插件 + Seedance 2.5 等模型，把真人 UGC 视频（每条 20–50 美元）替换成 AI 生成的拟真 UGC（约每秒 0.2 美元），给出从找爆款、造角色到出片的完整流程。

## 核心要点
1. UGC 套路：找人开新号、发“像路人发现好产品”的视频，每条 20–50 美元；视频结构就是“钩子（Hook）+ 产品演示”，同一个演示可搭配 5–10 个不同钩子做 A/B 测试。
2. 第一步选题：用 track 让 agent 拉取所在垂类近期的 TikTok/Instagram 爆款，约一分钟拿到列表，分析钩子写法，并挑出观众“愿意信任”的人物气质。
3. 造角色难点：直接让 GPT image 2.5 或 Gemini 3 Pro 根据截图复刻，结果“哪里不对劲”（大眼、娃娃脸、4K/超细节词导致 HDR 感的 AI 味）。
4. 技巧一：用 JSON 结构化提示词，强迫模型把每个细节都定义出来，限制它的“探索空间”，避免回落到默认长相；朋友 Harry 把它做成可复用 skill（输入任意人物截图，输出“气质相同但长相不同”的新角色），链接在视频描述里。
5. 技巧二：同一提示词在不同模型上差别很大，作者实测 Gemini 3 Pro 最拟真，GPT image 2.5 反而更偏娃娃脸；track 上可并行调用多模型对比。
6. 出视频：把角色图作为参考图交给 Seedance 2.5；但默认会拒绝过于写实的真人图。HeyGen 类平台提供绕过入口但加价很高；作者说官方渠道需要走“数字角色注册”流程，track 提供自动化的宽限制端点，0% 加价。
7. 技巧三：默认配音不对味，就把原爆款视频的音频剪下来作为音频参考，能最快复制节奏和语气。
8. 产品演示部分不必出角色：自己手机录屏，用 ElevenLabs/Fish Audio 克隆声音配旁白加字幕，再与多个钩子拼接。示例成片约 2.67 美元，钩子是“凌晨 3 点我的 agent 研究数百位客户并发邮件，醒来 12 个回复、4 个会议”。
9. 复杂视频的流程：做多角度角色设定 → 用图像模型做分镜 → 分镜 + 角色喂给 Seedance 2.5。作者的 UGC talking-head skill 已放进 track 的 GitHub 仓库。

## 提到的工具/链接
- track（开源，“agent 用的数据与工具 OpenRouter”，3000+ 接口）、Seedance 2.5、GPT image 2.5、Gemini 3 Pro、HeyGen、ElevenLabs、Fish Audio、Composio（参考账号）、UGC talking head skill / portrait clone skill（见视频描述的 GitHub）

## 是否值得细看
值得。流程完整可复现，三个技巧（JSON 提示词、多模型对比、音频参考）很实用。需注意：视频涉及绕过平台对写实人像的限制并批量伪装成“普通用户”的账号，使用前要考虑平台规则与披露合规；后半段同样带有 track 的推广。约 12–15 分钟。

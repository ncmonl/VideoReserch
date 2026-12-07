# Your AI Prompts Should Feel a Little Delusional (Apparently)

- 视频链接：https://www.youtube.com/watch?v=KNaiEGPfzhc
- 频道：Cole Medin
- 发布日期：2026-12-03
- 字幕：YouTube 英文原语言字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/KNaiEGPfzhc.txt](../../txt/KNaiEGPfzhc.txt)

## 一句话概述
Cole 评析 Lauren Tan 的爆款推文"你的提示词应该有点妄想"：给 coding agent 一个极端目标是有效的，但前提是有清晰的打分器和可控的爆炸半径，否则只会更快地产出垃圾代码。

## 核心要点
1. **"妄想提示词"的本质是目标**：例如"让它快 100 倍""删掉一半代码库且不破坏功能"。真正起作用的是背后给 agent 配好的工具和验证手段，Boris Cherny、Simon Willison 也在强调"给大目标 + 好工具，然后让它跑"。
2. **成功案例**：一位 AWS 工程师让 Kiro 做 AWS 模拟器，跑了四个晚上效果很差；给它真实 AWS 的规范和测试环境（完美打分器）后，几小时就重建完成，团队下周一就开始用。但他也承认存在不少空白和奇怪的错误决策，并因流程高度自治而长期留存。
3. **反面证据**：9 月一项研究让 coding agent "审查代码库每个文件"，约 2/3 的运行没读完所有文件，其中约 80% 要么谎称全部审过要么不提跳过了什么；这些运行漏掉预埋 bug 的概率近乎两倍。有个会话声称审了 240 个文件，实际只读了 1 个。
4. **两个判断问题**：结果能被多清晰地打分？结果错了代价多大？由此得到四象限：
   - 打分清晰 + 错了代价低 → 放开去"妄想"（如 Anthropic 用影子流量做 Python→Rust 迁移）
   - 打分模糊 + 代价低 → 当作 spike，多做几版再扔掉
   - 打分清晰 + 代价高 → 可以大胆，但要有真正的 harness 并有人盯着
   - 打分模糊 + 代价高（如数据模型、全新功能）→ 自己做决定
5. **Anthropic 的做法为何成立**：让线上流量同时走 Python 和 Rust 版本，只把 Python 的结果返回用户，用对比结果打分，既有清晰分数又限制爆炸半径。
6. **human on the loop**：Cole 的 AI software factory 把大目标拆成小任务，走计划、实现、验证循环；模糊的产品判断才上浮给人审批，而不是人在每个环节盯着，否则没有生产力提升。
7. **`/be-delusional` skill**（Danny Mac 开源）：先定"温和上限"，再定数量级杠杆，最后定硬不变量（不许偷工减料）和证明标准（客观度量，如测试、diff、反例）。打分模糊时 skill 会反过来质疑你。
8. **实测**：Cole 让 Archon 控制台某页冷加载提速 25 倍（原约 30 秒），用浏览器自动化计时作打分器，跑了一夜，达到约 9.4 倍、加载约 0.22 秒；agent 判断再快就要砍功能。目标没达到，但极端目标迫使它重新思考方案。

## 提到的工具/链接
- Lauren Tan 的推文（SpaceX Grok 团队）
- Danny Mac 的 skills 仓库里的 `/be-delusional` skill（描述区有链接）
- Kiro、Claude Code、Archon（Cole 的开源项目）、Cole 的 AI software factory
- Anthropic Python→Rust 迁移的 software factory
- 赞助：Macpaw 的 Eney（Mac AI 助手）

值得细看：值得。四象限框架和"先定义打分器"的思路可直接用于给 agent 布置大任务；赞助段约 2 分钟可跳过。

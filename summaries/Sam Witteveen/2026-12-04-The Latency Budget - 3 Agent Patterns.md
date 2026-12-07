# The Latency Budget - 3 Agent Patterns

- 视频链接：https://www.youtube.com/watch?v=ggIiousIwMo
- 频道：Sam Witteveen
- 发布日期：2026-12-04
- 字幕：YouTube 英文原语言字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/ggIiousIwMo.txt](../../txt/ggIiousIwMo.txt)

## 一句话概述
SambaNova 赞助视频：Sam 提出"延迟预算"思路——用户愿意等的时间是固定的，推理速度决定你能在预算内花多少 token 在推理、步骤和采样上——并用 SambaCloud 演示三种越来越"烧 token"的 agent 模式。

## 核心要点
1. **延迟预算**：用户愿意等待的时间是固定的（聊天几秒，修 bug 的 agent 可能几分钟），超过就不再使用。预算内有三种花法：让模型推理更久、让 agent 多走几步（工具调用、验证）、采样多个答案再让更强的模型挑最好的；这三者本质都是 token，所以推理速度决定你负担得起什么。
2. **模式一：并行采样加评判**：对一个边界条件多的编码题，用模型从未见过的测试集验证。单次调用 vs 同时采样 8 个，统计通过率，再让评判模型从通过的方案里挑最干净的并给理由。8 个采样加评判在快速推理下很快完成。Sam 提醒：有测试时测试比评判模型更可靠。
3. **模式二：顺序 agent 循环**：TypeScript 库里有若干失败测试，agent 只有四个工具（列文件、读文件、写文件、跑测试），一直循环到全绿。每一步串行等待，单次调用的延迟会被步数放大；API 延迟也会累积。工具要少而专，例如自建 `run_tests` 工具比直接给 shell 更可控。
4. **模式三：规划者加并行子 agent 加合并者**：规划者拆分成 5 个子任务，5 个 agent 同时读代码、写发现、提补丁，合并/验证者排名、应用最佳补丁并重跑测试，几分钟内完成。规划者用 GLM 5.3（判断力最强），工作者用 GPT-OSS、Gemma 4 等更快的模型；全部在同一 API 下换模型名即可。整个模式只需几百行普通代码，不需要框架。
5. **API 兼容**：应用里一套编排代码，底层可切换 OpenAI chat completions 和 Anthropic messages 两种协议，都指向 SambaCloud；迁移只需改 base URL、API key 和模型名。
6. **可视化瀑布图**：并行模式是规划者、堆叠的子 agent、再合并验证；循环模式是一条长链，所以快速推理对并行模式收益更大。
7. **关于 SambaNova**：2017 年成立，一开始就押注推理而非训练；芯片叫 RDU（可重构数据流单元），数据流架构像不停顿的流水线；目前用 SN40，正推出算力更大的 SN50。SambaCloud 为大型开源权重模型提供高速推理，据称独立评测（Artificial Analysis）表现很好，并声称不会查看或收集用户数据与提示词。
8. **活动推广**：12 月 9 日悉尼 AI Week（NeurIPS 期间）的实操工作坊"Build a Multi-Agent Harness on SambaNova Cloud with GLM 5.3"，SambaNova 提供云访问和额度。

## 提到的工具/链接
- SambaCloud / SambaNova（含 playground）、RDU、SN40/SN50
- 模型：GLM 5.3、MiniMax M3.1 Flash、GPT-OSS、Gemma 4
- Artificial Analysis（速度基准）
- 描述区有 playground 和工作坊链接

值得细看：值得看前半部分。"延迟预算"框架和三种模式对设计自己的 agent harness 有参考价值；后半部分是厂商和活动推广，可以跳过。速度与数据隐私说法为厂商自述。

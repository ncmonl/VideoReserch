# 10 Levels of Jev For Agentic Engineers

- 视频链接：https://www.youtube.com/watch?v=_U-O5lYhJ7Q
- 频道：IndyDevDan
- 发布日期：2026-09-28
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/_U-O5lYhJ7Q.txt](../../txt/_U-O5lYhJ7Q.txt)

## 一句话概述
IndyDevDan 把 Typesafe 推出的 Jev（可用 JSON 编程的低价、亚秒级"智能问答/分类"模型）拆成 10 个由浅到深的使用层级，演示如何把它嵌进 agent harness，用来替代大量不必要的 LLM/agent 调用。

## 核心要点
- **Jev 的定位**：不是 LLM，而是"可用 JSON 编程的智能问答"，相当于便宜、快速的智能 if 语句；与 agent 是"and 而非 or"的关系，是 agentic 工具箱里的第三类原语。
- **L1–L3 基础判断**：L1 是/否（如提示注入检测，带置信度）；L2 多选分类（如工单分诊：类型 + 优先级）；L3 复合评分（各维度打分，权重放在代码里调，调权重不用改 prompt，如工单紧急度、代码评审风险）。
- **L4 置信度闸门**：错误代价高于问人时，用置信度决定放行/拦截。典型例子是对 bash 命令判断"是否可逆、是否有破坏意图"（`git push --force` 0.99 不可逆，`ls -la` 只读）。
- **L5 意图/模型/agent 路由**：在昂贵 agent 前加一次便宜的判断，决定派给哪个 agent（浏览器 agent、fast agent 等），是迈向 out-loop 的第一步。
- **L6 Agent 内的工具调用守卫**：在 PI coding agent 的 pre-tool-call hook 里用 Jev 判断 bash/write 调用，`rm -rf`、force push、写 `.env` 都会被拦下。好处是不必穷举危险命令，靠泛化判断覆盖没见过的写法。
- **L7 自动决定何时 compact**：agent 在 6K/10K/14K token 分别提示、建议、请求压缩，并让 Jev 判断"当前请求是否已切换任务"，在任务边界触发自压缩。体现"模型里套模型"。
- **L8–L9 廉价读文件与规模化**：给 agent 加 `ask_jev_file_*` 工具，不把文件读进主模型上下文，直接对文件问是/否或分类；L9 对 glob/整个仓库并行问同一个问题（如"有没有 TODO/已知 bug"），7–10 个文件亚秒级返回，先筛后交给强模型。
- **L10 Agentic Jev**：让 agent 自己决定何时调用 Jev，用来分类测试失败、评估修复风险、验证修复，作为自我校验层。
- **成本**：官方对比中同样调用比 DeepSeek Flash 便宜约 4 倍，比 Fable 5.1 便宜约 600 倍（百万次约 $20 对 $11,000）。作者强调 Jev 不适合长时间运行的 agent，也不该拿来操作 UI。

## 提到的工具/链接
- Jev（Typesafe）；PI coding agent；Gemini 3.8 Flash、DeepSeek V4 Flash、Opus、Fable 5.1 等模型（用于价格对比）
- 上周的"自压缩 PI agent"视频；作者的 damage-control 项目
- 视频描述中附有演示代码库和可交给 agent 的 skill（具体链接字幕中未给出）

**是否值得细看**：值得。如果在做 agent harness、工具守卫或要大规模做分类/路由，L4、L6、L8–L9 最有参考价值；L1–L3 看一遍概念即可。注意其中大量价格与性能数据来自作者演示和厂商对比，需自行验证。

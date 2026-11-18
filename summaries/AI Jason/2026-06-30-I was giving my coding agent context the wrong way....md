# I was giving my coding agent context the wrong way...

- 视频链接：https://www.youtube.com/watch?v=iWRmtPdFbGw
- 频道：AI Jason
- 发布日期：2026-06-30
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/iWRmtPdFbGw.txt](../../txt/iWRmtPdFbGw.txt)

## 一句话概述
推荐开源的 codebase-memory MCP：用纯程序化方式（C/C++ 实现）把代码库索引成调用关系图，配合 pre-tool-use hook，让 agent 少读文件、更清楚改动影响面，作者实测 token 约减半。

## 核心要点
1. 痛点：大型/多仓库代码里，agent 先 grep，再逐个读文件，大量代码塞进上下文；子 agent 虽可控制上下文但慢。代码库本身就是图（import、调用都是边），agent 却把它当平面文本。
2. 方案：codebase-memory MCP 提取函数/方法/类并建立跨文件（甚至跨仓库）的关系图，整个过程不涉及 LLM，速度很快——Linux 内核约 3 分钟索引完，小项目数秒；作者的 monorepo 几秒完成。
3. 对比之前依赖 LLM 生成知识图（易过期）或不贴合 agent 工作流的方案，它更可靠。
4. 工具集：get_architecture（总览）、search_graph（定位节点）、trace_path（调用链/影响面）、图查询（如“调用 handle_order 却没有测试覆盖的函数”）、代码片段、detect_changes（PR 评审时看架构影响）。
5. 关键设计：用 pre-tool-use hook。agent 即使忘了用图搜索而直接 grep，hook 也会把图查询结果附加进 grep 的返回里，不依赖 agent 主动选择专用 MCP 工具。作者建议所有做 MCP 的人采用这种模式。
6. 安装：官方有基础命令和带 --ui 的图形化版本（可在本地端口打开图的 Web UI）；让 agent“使用 codebase memory MCP”时会引导建立索引，并自动按文档忽略部分目录。
7. 实测（Super Design 中被隐藏的 canvas lock 机制）：追踪 create design draft node 的流程，使用 MCP 约 1.1 万 token 对比不用时约 3.8 万；追问“改动 lock 会破坏什么”，用 MCP 1 分钟找出全部 13 个调用点，约 3.3 万 token 对比 6.4 万。
8. 作者已把它加进 setup-codebase-harness skill（含端到端测试、本地起服务脚本、Crabbox 并行测试、loop 最佳实践），在 AI Builder Club 的 GitHub 仓库。

## 提到的工具/链接
- codebase-memory MCP（C/C++，开源，GitHub 仓库名以视频描述为准）、Claude Code/Codex hooks、Crabbox、setup-codebase-harness skill、Super Design

## 是否值得细看
值得，尤其是中大型代码库用户；“用 hook 把图信息塞进 grep 结果”的设计模式也值得参考。省约 50% 为单一案例实测，实际收益因代码库而异。约 10 分钟。

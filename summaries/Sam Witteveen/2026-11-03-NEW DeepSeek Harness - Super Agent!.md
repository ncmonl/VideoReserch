# NEW DeepSeek Harness - Super Agent!

- 视频链接：https://www.youtube.com/watch?v=OrcsMi2-IcM
- 频道：Sam Witteveen
- 发布日期：2026-11-03
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/OrcsMi2-IcM.txt](../../txt/OrcsMi2-IcM.txt)

## 一句话概述
DeepSeek 发布研究原型 Super Agent：一个常驻 GitHub 仓库、监听 issue/PR、自动开独立会话干活并提交 PR 的智能体，更值得关注的是它完全由插件和配置补丁搭在 DeepSeek Harness（DSH）之上，没有改动核心。

## 核心要点
1. Super Agent 做什么：不再由人开会话对话，而是 agent 监听团队工作场所（目前是 GitHub 和字节的飞书），被授权的人提出请求后，它创建工作项、在独立目录里开会话、完成工作并回复，通常附带 PR；DeepSeek 内部已持续运行，用于复现修复 bug、回应代码评审，甚至改进 DSH 自身。这是研究原型，非官方产品，部分设计只是未来方向。
2. Harness 比模型更重要：Frontier Harness Eval 用 Kimi K3 在 9 个 harness、12 种配置、30 个任务上测试——Codex 通过率 66.7%，DSH 与 Claude Code 均 63.3%，但每个成功任务成本 DSH 约 $3.28、Claude Code 约 $18.34，最贵与最便宜配置相差约 17.5 倍（样本小，一题约 3.3 分，仅作参考）。建议评估模型时至少换 2–3 个 harness。
3. DSH：8 月 13 日随 DeepSeek V4 Pro 发布，MIT 许可，有 Web UI 和桌面端，npx 一条命令即可启动，不绑定 DeepSeek 模型，支持 OpenAI 兼容端点；“一切皆插件”——路由器、工具注册、会话日志、甚至 agent 循环都是插件。底层是 Cordis 框架（北大团队论文），主打时间可组合（卸载即完全撤销）和空间可组合（按依赖自动激活/停用）。
4. 配置分层：bundles → profile 的 cordis.patch YAML → home 级补丁 → 命令行，每层可按插件 ID 替换配置；有 dump config 查看实际加载树；四种模式（standard、PGC、minimal、creator），creator 模式可在对话中描述插件，由 agent 写好、安装并验证；核心仓库不再接收外部 PR，贡献方式是写插件。
5. Super Agent 的集成就是 cordis.patch.yaml：插入核心插件及 GitHub / 飞书 watcher 插件；worker 使用精简的标准预设（无提问、无计划模式、无 web fetch、无子 agent），超过 5 秒的命令自动转后台，方便 worker 及时看到新评论。
6. 架构：上层一个长期运行的 router 会话负责人机交互与分派，下层 worker 各自隔离会话、不直接与人交谈；每个外部触发先经过“gate”（纯代码，非模型）做白名单和是否@到 agent 的确定性检查，通过后才由模型判断，生成带“mandate”（谁要求、遵循什么规则、权限范围）的 ticket 交给 worker。
7. 省 token 设计：worker 认领 ticket 后订阅对应对话，后续评论绕过 router 直达 worker；关闭该机制时 router 决策增加 30%。
8. router 不是瓶颈：触发在 router 推理期间堆积并批量处理，触发率从 1/分钟升到 40/分钟时平均批大小 1→2.8，单次延迟 2.5s→3.9s，但每个决策耗时 6.4s→1.6s；router 用便宜快速模型即可，强模型留给 worker，Sam 想用开源模型试试。
9. 设计哲学：用最少的人类注意力换取最大价值；只在被授权的人请求或团队规则允许时行动，未被请求的工作先以“只记录会做什么”的模式验证，有结果或需决策时才发声。
10. 局限：原型；仅支持一个 GitHub 仓库（但有 cookbook 可加数据源）；实验是合成负载、小样本；提示注入、凭据泄漏、跨设备权限等安全问题尚未解决，建议在本地模型、隔离环境中使用。

## 提到的工具/链接
- DeepSeek Super Agent、DeepSeek Harness (DSH)、Cordis、Frontier Harness Eval、Kimi K3、Codex、Claude Code、Open Code、Pi、飞书；仓库、论文、基准链接在描述区；另提到 VentureBeat 播客 Beyond the Pilot

## 是否值得细看
值得。做 agent 基础设施/多 agent 编排的人应细看（router + worker、gate、mandate、批处理这些设计很可借鉴）；只想了解动向可看要点 1–3 和 6–9。

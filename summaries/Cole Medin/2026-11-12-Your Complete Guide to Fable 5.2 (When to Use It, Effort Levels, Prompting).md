# Your Complete Guide to Fable 5.2 (When to Use It, Effort Levels, Prompting)

- 视频链接：https://www.youtube.com/watch?v=fLjGgbW0Ki8
- 频道：Cole Medin
- 发布日期：2026-11-12
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/fLjGgbW0Ki8.txt](../../txt/fLjGgbW0Ki8.txt)

## 一句话概述
Cole 认为 Fable 5.2 在开放式、大决策类任务上明显强于 Opus 5.5，但价格约为 Opus 的两倍以上，因此应"Fable 规划、Opus 执行"，并给出各自的推荐 effort 等级和 4 条提示词技巧。

## 核心要点
1. **能力与成本并存**：Fable 5.2 更"自觉"（例如被要求不回复时真能输出空回复），在架构设计等大决策上表现突出；但 Artificial Analysis 测试中 max 推理平均每任务 $26.54，Opus 5.5 不到一半；high 档 Fable $9 vs Opus $3.46，且 Fable 并没有更省 token。
2. **简单/定义清晰的任务没有优势**：如 Frontier Code 2.0 上两者相当，Fable 却近乎两倍成本；有用户在 $100 档 Claude Code 计划上 20 分钟用光 5 小时额度。
3. **核心建议：Fable 负责 plan/search/decide，Opus 5.5 执行**。先用一个会话让 Fable 加载代码、搜索、做决策并写出 plan.md 交接文档，再新开会话 `/model` 切到 Opus 读取并实现、验证。
4. **把 Opus 解决不了的问题交给 Fable**：把和 Opus 来回讨论的对话记录丢给 Fable，约 10 分钟就给出更完整的方案。
5. **推荐 effort**：Fable 用 high（medium→high 提升明显，56→62；high→xhigh 无增益，max 仅多 3 分但成本 $9→$26.5，几乎不值）；Opus 在定义清晰的任务上用 medium 常足够，偶尔 high，不要 xhigh/max，也不要 low。
6. **提示技巧 1：赋予所有权**，如"你是此代码库的长期维护者，设计由你决定"，清理重复代码的比例从不到 10% 升到约 70%（仅用于 Fable 规划会话）。
7. **提示技巧 2：子代理默认会继承 Fable，很浪费**。应显式指定子代理用 Sonnet/Opus（自定义子代理在 YAML front matter 中设置 model）；限额消耗异常快多半是这个原因。
8. **提示技巧 3/4**：描述目标结果而不是具体步骤；每次新模型出来都要"消减"（ablate）CLAUDE.md 等规则文件里已不需要的内容。

## 提到的工具/链接
- Claude Fable 5.2、Opus 5.5、Artificial Analysis 基准
- Claude Code `/model`、`/advisor`（让 Opus 周期性请教更强模型，但 Anthropic 研究表明省钱有限）
- Archon（Cole 的开源 harness builder，可做 Fable 规划 → Opus 执行的工作流）
- Claude 官方 cookbook 的 orchestration pattern
- Firecrawl（赞助，plugin 可建定时 monitor 监控 GitHub 上的 Claude Code bug）
- Cole 的 ablate AI layer skill

## 是否值得细看
值得。篇幅约 15 分钟，核心结论（Fable 规划 + Opus 执行、high/medium 档位、子代理指定模型）可直接落地；基准数字可看图表部分。

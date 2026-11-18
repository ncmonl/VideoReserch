# AI Engineering Full Course - Build and Deploy a Real AI App

- 视频链接：https://www.youtube.com/watch?v=XzjSx7u9mGw
- 频道：Dave Ebbelaar
- 发布日期：2026-10-30
- 字幕：en-orig（原语言自动字幕，已完整获取；约 3.5 万词的长课程，总结基于开头、结尾及各章节抽样阅读，细节部分未逐句通读）
- 文字稿：[txt/XzjSx7u9mGw.txt](../../txt/XzjSx7u9mGw.txt)

## 一句话概述
一门全栈 AI 工程实战课：为虚构的户外用品卖家 Harbor & Pine 从零做一个"AI 客服邮件 Agent"——Gmail 轮询、FastAPI、Pydantic AI + Claude、Supabase 数据库、评测（evals）、React 管理后台，并用 Docker 部署到 Hostinger 服务器。

## 核心要点
1. **项目来源**：基于 Dave 的公司 Data Lumina 为 6 家企业做过的真实客服自动化。流程：客户来信 → Agent 读邮件线程 → 在知识库中检索 → 生成回复；不确定的转人工，由后台仪表盘处理。示例商品为充气桨板与平板包装货架。
2. **起步**：用 `uv init`（Python 3.13，无打包模式）建项目，FastAPI + 健康检查接口，Pydantic Settings 管理配置；配合课程配套的文字指南，让 Cursor/Claude Code/Codex 等编码 Agent 读指南辅助搭建。
3. **Gmail 接入**：建议使用测试 Gmail 账号；在 Google Cloud Console 创建桌面客户端并授权 `gmail.modify`（读、发、打标签）。实现每 30 秒轮询一次收件箱的 `poll`，对新邮件处理并打上"AI processed"标签。真实场景中可换成 Zendesk、Help Scout 等工单系统。
4. **数据库**：Supabase（Postgres，通过 session pooler 连接，psycopg2）存储事件和工单（ticket、消息）。
5. **知识库与 AI 流水线**：先建知识库并编写脚本载入/填充数据；流水线先**分类**每封邮件，再由专门的 Agent 回复。**硬编码护栏**：对自动回复、通讯类邮件等直接物理阻断，不依赖 prompt。**替换/退款规则**以代码形式表达业务逻辑（`rules.py`）。
6. **工程经验**：客户不满、Agent 出错时，通常答案不是换更强的模型，而是拆分——为特定场景建专门的 Agent/分支；"分类→处理"的结构足够应对大多数客服场景（Sonnet 级别模型）。
7. **调试技巧**：开发时可绕过邮件，直接把问题发给模型，只运行 AI 流水线部分，避免反复发邮件等待。
8. **评测（evals）**：基于 golden dataset 建立评测运行器，跑多轮并根据失败用例调整 prompt，最终达到 100%；模型输出有随机性，可能需要多跑几次。可进一步用更强的模型（如 Opus）基于生产数据自动优化 prompt。
9. **部署**：在 Hostinger 创建 Ubuntu 服务器，设置 SSH 密钥和防火墙规则（只允许自己的 SSH key 与 IP），用 Docker 部署，使应用在后台持续运行；展示日志与端到端验证（回复邮件、数据库有记录）。
10. **管理后台**：React 仪表盘，`npm run build` 构建后部署，团队可监督整个流程和转人工的工单。
11. **作者的后续引流**：GenAI Accelerator 课程（事件驱动、webhook、队列、RAG、监控、域名与 Caddy 部署等）以及自由职业社区链接。

## 提到的工具/链接
- Python 3.13、uv、FastAPI、Pydantic / Pydantic Settings / Pydantic AI、Anthropic Claude（Sonnet 为主，可换 OpenAI/Grok 等）
- Gmail API / Google Cloud Console、Supabase（Postgres）、psycopg2
- Docker、Hostinger VPS（Ubuntu）、Caddy（后续课程中）
- React、Node 22+、npm
- Cursor / Claude Code / Codex（编码 Agent）
- 配套免费文字指南（描述中）；Dave 的 Python for AI 课程、GenAI Accelerator

## 是否值得细看
**值得（需要时作为参考课程）**。全栈端到端、来自真实客户项目，覆盖邮件自动化、护栏、评测、部署，很适合作为 AI 工程作品集或客服自动化的参考。但体量约 3.5 万词（数小时），建议先看开头结构和结尾总结，再按章节（分类/Agent、evals、部署）跳看，并配合文字指南阅读。

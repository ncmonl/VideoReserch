# Hackers Are Coming for Your AI Coding Agent (Lock It Down Now)

- 视频链接：https://www.youtube.com/watch?v=0q0UbO4oqgQ
- 频道：Cole Medin
- 发布日期：2026-11-23
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/0q0UbO4oqgQ.txt](../../txt/0q0UbO4oqgQ.txt)

## 一句话概述
Cole 用近期真实案例说明攻击者正通过 AI 编码助手的配置、依赖和泄漏的密钥发起攻击，并给出一套马上能做的自查办法和他做的 audit 配置 skill。

## 核心要点
1. 背景：近期接连出现大型宕机和入侵（Apple、Cloudflare、Microsoft、航空、银行、美国政府犯罪数据库被黑），Cole 认为其中不少可能是攻击，攻击者正用 AI 更快地找漏洞并规模化执行；这个系列针对使用编码 agent 的工程师。
2. 案例一（Google Threat Intelligence 报告）：攻击者用 LLM 伪造招聘人员身份做社交工程，之后直接改组织的 `.claude/settings.json`，写入 hook，使用户一启动 Claude Code 就自动下载后门，说明 agent 的配置本身就是攻击目标。
3. 案例二：Microsoft agent framework 的 Python 包被投毒，两个版本安装了 Python 启动钩子，静默收集凭据、环境数据和云身份令牌；危险在于我们常把安装和升级依赖交给 coding agent。
4. 不要把凭据直接给 coding agent：对话历史以明文存在本机（通常是 JSONL）；agent 把含密码的命令加进允许列表后，密码又明文落在 `.claude/settings.local.json`，很容易被提交进仓库。Airo 扫描发现 1,122 份公开的 settings.local.json 含至少一个密钥；Cursor 给 Fireworks 的一个 key 也曾暴露。
5. LLM jacking：攻击者大规模扫描暴露的 LLM API key 并盗刷，单日欺诈费用有超过 $10 万的，累计最高到 $100 万；Amazon 的蜜罐实验显示全网有成千上万扫描器持续探测。对策很简单：给每个 API key 设额度上限（如 OpenRouter 的每周限额、永久上限 $50），无论开发还是生产。
6. 立刻可做的自查：Claude Code 启动时会对未经询问就运行命令的 hook 发出警告；定期用 `/hooks`、`/mcp`、skills 列表等命令检查 AI 层里到底启用了什么；skill 也附带脚本，同样可能有风险。
7. audit skill（agent config audit）：约 10 分钟可在任意仓库运行，检查启动时执行代码的配置、投毒依赖、本地配置里的密钥、对话历史里的密钥、假编辑器扩展、LLM jacking 入口，以及全局规则/CLAUDE.md 中的隐藏指令，也会回溯 git 历史找泄漏；会有误报，主要关注 agent 配置而非业务代码。
8. 推荐做法：凭据放 `.env`，让 agent 通过环境变量使用而不去读文件，并用 hook 硬性禁止 agent 读取 `.env`。

## 提到的工具/链接
- audit config skill（链接在视频描述区）、Blacksmith（赞助商，GitHub Actions 加速与日志搜索 CLI，每个组织每月 3000 免费分钟）、Archon（Cole 的开源项目）、Claude Code、OpenRouter、Google Threat Intelligence 报告、Airo 扫描报告

## 是否值得细看
值得。时长短、可操作性强，用 coding agent 的人都该看；至少照做要点 5、6、8（给 key 设限额、审计 hooks/MCP、禁止 agent 读 .env），并跑一遍 skill。

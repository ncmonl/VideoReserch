# Run Your Coding Agents in the Cloud with Herdr

- 视频链接：https://www.youtube.com/watch?v=s4stoQM_LT8
- 频道：Dave Ebbelaar
- 发布日期：2026-09-28
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/s4stoQM_LT8.txt](../../txt/s4stoQM_LT8.txt)

## 一句话概述
手把手教程：在 Hostinger 租一台 VPS，装好终端复用器 Herdr，再配置 Claude Code、Codex 等编码代理，关掉笔记本后代理仍在云端持续运行。

## 核心要点
1. Herdr 是为编码代理设计的终端复用器，在本机运行自己的服务，关终端也不会中断会话；但合上笔记本仍会停，所以把它搬到 VPS 上形成持久的云端工作区，可从任何设备接入。
2. VPS 建议至少 8GB 内存；因内存短缺各家涨价 2–3 倍，他认为 Hostinger 仍有竞争力，购买时可直接选带 Herdr 的预装模板（优惠码 DAVE VPS 再 10%）。
3. 安全配置：设置 root 密码 + 用 ssh-keygen 生成 SSH 密钥并把公钥添加到 Hostinger；先用 Web 控制台验证，再从本机 ssh 连接，并在 ~/.ssh/config 里写 Host 别名（如 agent-cloud）。
4. 新建非 root 的 developer 用户专门跑代理，给它授权同一把 SSH 公钥，并让它能使用 Herdr；系统级改动再用 root 登录。
5. 可选的防火墙：只允许白名单 IP 访问 22 端口（需固定 IP，他们用 NordLayer 专用 IP），防火墙规则可在 Hostinger 多台 VPS 间共享。
6. 在 developer 用户下安装 Claude Code 和 Codex，用 device 授权方式登录：gh auth login（github.com/login/device）、claude auth login（粘贴时不显示字符，直接回车）、codex login --device-auth（可能需先在 OpenAI 安全设置里启用 device 授权）。
7. 创建 repositories 目录并 git clone 项目；运行 herdr integrations install claude / codex 并安装 Herdr skill，可让 Codex 与 Claude 子代理互相拉起，实现多代理协作。
8. 也可用 Cursor/VS Code 的 Remote SSH 连接同一服务器，在可视化界面浏览文件、提交 PR，同时在终端里使用同一 Herdr 会话；他还准备了日常工作流文档（含本地预览端口转发等）。

## 提到的工具/链接
- Hostinger VPS、Herdr（terminal multiplexer for agents）、Claude Code、Codex、Grok、GitHub CLI、SSH/ssh-keygen、NordLayer、Cursor/VS Code Remote SSH；描述区含 proposal framework 免费资源和他之前的 Herdr 完整教程

## 是否值得细看
值得。想让编码代理脱离本机、长期在云端运行的人可照着做，步骤清晰完整，约 25–30 分钟；先看他上一期 Herdr 介绍视频效果更好。

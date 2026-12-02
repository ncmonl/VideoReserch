# The Best Defense Against This Wave of AI Attacks: Hack Yourself First (Try This Now)

- 视频链接：https://www.youtube.com/watch?v=f1gAilgILeI
- 频道：Cole Medin
- 发布日期：2026-11-26
- 字幕：YouTube 原语言英文字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/f1gAilgILeI.txt](../../txt/f1gAilgILeI.txt)

## 一句话概述
攻击者用 AI 提速，防守也得用 AI 提速：在上线前先用编码 Agent "黑自己的应用"。流程是先让 hunter 广撒网找疑似漏洞，再由独立的 validator 逐条反驳，驳不倒的才去复现和修复。视频演示了 Cloudflare 开源的 security-audit skill 在 Archon 代码库上的真实审计，是 Cole 安全系列的第二期，上一期讲的是保护编码 Agent 本身。

## 核心要点

### 1. 背景：AI 让攻击变得又快又广
- FBI 警告过一种黑客 Agent，从选定目标到拿下机器最高权限不到 3 小时。
- 有研究者用编码 Agent 大约一小时就找到了 Java 的一个严重漏洞。
- PHP 中一个存在多年的漏洞也是借助 AI 才被发现的。
- 所以无论做什么项目，安全都应该放在首位。

### 2. 攻击者的工作流：Hunter + 魔鬼代言人
- **Hunter Agent**：深挖应用和源码，任何像漏洞的东西都先拎出来，即使没把握也要。追求覆盖面，因为真实漏洞通常很隐蔽。
- **Validator Agent**：每个疑似漏洞单独起一个 Agent，唯一任务是**尽力证明它不是漏洞**。它不能自己登记新发现，因为让 hunter 自己检查自己的结果，它会自信地全部通过。
- 驳不倒的才进入实际利用阶段。前面那位 Java 研究者就是这么做的：绝大多数发现都被否掉了，只剩一个真货。

### 3. Hunter 要问的 5 个核心问题
1. 不该进来的人能进来吗？（登录、登出）
2. 一个用户能以任何方式看到另一个用户的数据吗？
3. 应用、源码、数据库里有暴露的密码或 API key 吗？
4. 外人能骗过你应用里的 AI 吗？（消息、GitHub issue 等输入带来的 prompt injection）
5. 有人能刷爆你的账单或把应用搞崩吗？

### 4. 实战：Cloudflare security-audit skill
- 开源项目，GitHub 上近 8 万 star。Cloudflare 还配了一篇博客，讲他们如何发现、证明和修补漏洞。
- 安装方式和其他 skill 一样，`npx` 一条命令（README 里有），然后对编码 Agent 说"做一次完整的安全审计"即可。
- Cole 在自己最大的开源项目 Archon 上的实际运行过程：
  - 先跑几个 recon 子 Agent 收集代码库上下文，以决定需要多少个 hunter、每个怎么写 prompt。
  - 先并行跑 12 个 hunter，之后又追加，总共 18 个（本质上还是"一个 hunter"，只是为了速度拆分）。
  - 每个疑似漏洞配一个 verifier 去唱反调。
  - 因为机器上没有沙箱，他让 Agent **不要真去执行 exploit**，只做"看代码能否驳倒"这一步。有沙箱的话，skill 可以自动完成实证。
  - 结果：只确认了 1 个低危问题，在认证服务里。
- **复现与修复放到新会话里做**（这样控制权更大）：让新会话先读报告，写一个测试：登录、保存 session cookie、登出，再拿旧 cookie 请求 `/verify`。测试证实漏洞存在后，在同一会话里修复并提 PR，完成"自黑"闭环。
- 复现方式取决于漏洞类型，可以是单元测试、集成测试，也可以让 Agent 像真实用户一样操作应用。

### 5. 多久做一次
- 可选时机：每个 PR、定期（比如每周）、每次大版本发布前、外部依赖或托管基础设施打安全补丁之后。Google 发现攻击者会把安全补丁反推成攻击手段。
- Cole 的推荐：**每次发布前跑一次**，发现的问题顺手修进这个版本。
- 只能用在自己的应用上。

## 提到的工具/链接
- Cloudflare security-audit skill：https://github.com/cloudflare/security-audit-skill
- Archon（Cole 的开源项目，演示用的审计对象）
- Claude Code 等编码 Agent，sub agents / background agents
- Dynamous AI Software Factory Bootcamp：https://dynamous.ai/ai-software-factory-bootcamp
- 赞助：MacPaw 的 Mac AI 助手 Eney：https://bit.ly/Eney_ColeMedin

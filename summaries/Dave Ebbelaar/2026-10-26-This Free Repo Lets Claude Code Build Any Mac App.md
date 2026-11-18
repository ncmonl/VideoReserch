# This Free Repo Lets Claude Code Build Any Mac App

- 视频链接：https://www.youtube.com/watch?v=gN6wl-OX8-Q
- 频道：Dave Ebbelaar
- 发布日期：2026-10-26
- 字幕：en-orig（原语言自动字幕，已完整获取）
- 文字稿：[txt/gN6wl-OX8-Q.txt](../../txt/gN6wl-OX8-Q.txt)

## 一句话概述
Dave 分享他开源的 Bama（Build Any Mac App）：一套打包为 Claude Code 插件的 skills，让 Agent 从构思、规划、编码、设计到发布，端到端地构建高性能、原生 Swift 的 macOS 应用，用来替代日常订阅类工具。

## 核心要点
1. **动机**：他用 Claude Code 做了一个替代约 10 个工具的 Mac 实用工具 Onyx（窗口吸附、窗口切换、启动器、剪贴板历史、取色器、截图/录屏等）、一个克隆版待办应用，连本视频的录制/剪辑/导出都用自己做的 Mac 应用。优点：原生 Swift、性能好、数据私有、无账号无订阅。
2. **与 reverse-engineer-anything（REA）的关系**：REA 用来弄清某个产品怎么构建；Bama 是它的延伸——把"理解"变成美观、优化的原生 macOS 应用，解决直接转换时外观差、系统不兼容的问题。
3. **仓库结构**：Skills 分五类——start（开始）、planning（规划）、coding（编码）、design（设计）、shipping（发布），包含他作为工程师构建产品的经验，特别重视 UX 和设计（这是 AI 编码 Agent 的弱项）。
4. **使用方式**：作为 Claude 插件安装（让 Claude 读仓库或手动粘贴命令），也可用 `/bama`；只要在对话里提到构建 macOS 应用就会自动调用这些 skills。其他编码 harness 的说明也在仓库里。
5. **Specs 目录**：仓库提供 Onyx 各功能的完整 spec（如窗口吸附），把 spec 链接粘贴给 Claude 并说"用 Bama skill 构建"，几分钟内得到应用基础，再逐步添加功能（窗口 → 切换器 → 启动器 → 首页概览）。
6. **设计 skills**：可截图喜欢的应用，借助 Claude Code 的 computer use 逐页截图并生成设计系统（按钮、字体、颜色、UI 风格）。
7. **性能 skill**：针对视频/音频/GPU 密集型应用，内置"度量 → 改进"的科学循环；他用它把视频编辑器的导出时间缩短了 10 倍。
8. **架构 skill**：随着代码增加，自动按软件工程最佳实践重构。
9. **Agent CLI skill**：构建应用的同时生成配套 CLI，让 Agent 也能原生操作这些应用（如让 Claude Code 管理自制邮件或待办应用）。
10. **观点**：自己做工具可避免供应链攻击、数据共享和订阅，未来更多人会这么做。

## 提到的工具/链接
- Bama（Build Any Mac App）GitHub 仓库（描述中，免费）与 reverse-engineer-anything 仓库
- Claude Code、Swift / 原生 macOS 开发
- Glido（赞助的听写工具，支持把任务直接发给 Claude/Codex，首月 Pro 免费）

## 是否值得细看
**值得看（Mac 用户、想做自用原生工具的人）**。时长短（约 1800 词），直接给出可用仓库，设计与性能 skills 的思路对做任何原生应用都有参考价值。非 Mac 用户可略过，只借鉴"把个人工程经验打包成 skills"的做法。

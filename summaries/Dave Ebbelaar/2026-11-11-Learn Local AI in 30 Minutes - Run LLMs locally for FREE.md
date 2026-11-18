# Learn Local AI in 30 Minutes - Run LLMs locally for FREE

- 视频链接：https://www.youtube.com/watch?v=OSnAd5SuT_k
- 频道：Dave Ebbelaar
- 发布日期：2026-11-11
- 字幕：en-orig（原语言自动字幕，已完整获取）
- 文字稿：[txt/OSnAd5SuT_k.txt](../../txt/OSnAd5SuT_k.txt)

## 一句话概述
Dave 手把手演示本地 AI 全流程：用 Ollama 运行本地模型，借助 AI 编码 Agent 做出 Tauri（Rust + React）桌面聊天应用，再接入 Pi 编码 harness 让本地模型读写文件，并打包成真正安装的 macOS 应用。

## 核心要点
1. **前置条件**：至少约 20GB 可用内存；macOS 使用统一内存，Windows 最好看 GPU 显存。先用 Ollama 跑一个小模型（如 Qwen3 1.7B）验证设备是否可行，Ollama CLI 可看耗时、token 速度等统计。
2. **模型知识**：模型越大通常越聪明；量化（16/8/4 bit）能大幅缩小体积、质量损失很小，所以多数模型用 Q4；**MoE（混合专家）** 每个 token 只激活部分专家，所以 30B 的 MoE 模型可能比 27B 的稠密模型更快（如 Qwen3 30B、GPT-OSS 20B）。他推荐能跑的话尝试 Qwen 27B 的 Q4 多 token 预测（speculative decoding）版本，笔记本上约 20 tokens/s；GPT-OSS 20B 约 50 tokens/s。
3. **Ollama 本地 API**：安装后后台自带一个本地服务，可用 curl 查询模型列表、对话并流式输出，这是应用开发的基础。
4. **Tauri 应用**：Rust 后端 + React 前端，用系统 WebView（macOS WebKit / Windows WebView2），避免 Electron 的臃肿。需要 Rust、Node.js、pnpm。他从自己的 GitHub 仓库起步，再让 AI 编码 Agent（Cursor）按配套文档完成"连接 Ollama"的命令（列模型、模型参数、流式对话）。第一次提问要加载模型进内存（首 token 约 9 秒）。
5. **macOS 27 自带 Foundation Models CLI**：系统默认附带约 20B 的 MoE 模型，可 `fm chat` 直接使用，他认为操作系统内置模型会越来越重要。
6. **接入 Pi harness**：Pi 是极简开源编码 harness，只有 read/write/edit/bash 四个工具，更适合小型本地模型（OpenCode 工具更多，更适合前沿大模型）。接入后本地模型就能在选定文件夹里读代码、回答项目问题。
7. **打包为真实应用**：让 Agent 把 Tauri 项目打包并安装到系统（Windows 同理），这样可以在 dev 模式下让模型修改应用而不会把自己关掉。
8. **实测**：用 Qwen 27B 让本地模型给应用加暗色模式，成功但耗时超过 10 分钟——说明本地模型做真正的编码仍受硬件和能力限制。
9. **作者结论**：别指望用本地模型取代日常编码；更有价值的是做小而私密、可定时的自动化，例如用 MCP 连接 Gmail，每天凌晨自动分类、打标签、起草回复，慢一点也无所谓。

## 提到的工具/链接
- Ollama（Qwen3 1.7B / 30B、GPT-OSS 20B、Qwen 27B Q4 MTP）
- Tauri、Rust、Node.js、pnpm、React
- Pi 编码 harness、OpenCode；Cursor（视频中用的 IDE）
- macOS 27 Foundation Models CLI（`fm`）
- 配套文字指南与 GitHub 仓库、Dave 的原生 macOS/Windows 应用仓库（描述中）
- Glido（听写工具，视频中使用）；他的自由职业社区引流

## 是否值得细看
**值得看（想做本地 AI 的人）**。涵盖概念（量化、MoE、统一内存）与可复现的实操流程，且用 AI 编码 Agent 完成 Rust 部分降低了门槛。若只关心概念，看前半段即可；后半段 Pi 与打包部分可按需。

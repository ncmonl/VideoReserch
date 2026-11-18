# I was building loops wrong...

- 视频链接：https://www.youtube.com/watch?v=JQ_We_ztxrI
- 频道：AI Jason
- 发布日期：2026-07-13
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/JQ_We_ztxrI.txt](../../txt/JQ_We_ztxrI.txt)

## 一句话概述
总结作者团队在 Super Design 里运行数月的“循环（loop）”经验：一个可放心放手的循环由“契约 + 状态/日志文件、触发器、agent（找活/执行/验证）、进化循环”组成，并开源了管理工具 Loopery。

## 核心要点
1. 现状：agent 每 30 分钟醒来扫代码、看服务日志、提 PR，verify agent 会附证据，低风险修复可自动合并；还有 CRM 生命周期 agent 与多语言工单自动处理。难点不是搭个循环，而是设计让你敢走开的护栏。
2. 循环契约（一份 markdown，相当于“宪法”）含三块：目标（赢的标准/有无终点）、边界（哪些自己做、哪些必须升级给人）、SOP；之后是状态（当前假设、待办、需跟进的已发布事项，要小而精）与追加式日志（防止每天重复发现同样噪音）。
3. 例子：react-doctor 每日扫描并挑最关键问题修复（隔离 worktree 子 agent、验证流程、可自动合并的范围）；文档维护循环（对比 24 小时变更与 README/指南，规则里写明“不要为显得忙而重写准确的文档”）；CRM 循环（分群、自动外联或起草待批）。
4. 四种触发器：①持续 while 循环（/goal，适合有即时反馈的任务，可设轮数/token 预算）；②定时（Codex automation、Claude Code 的 loop/schedule，区别在云端还是同会话）；③事件（邮件、服务故障，需要自己起本地 daemon 暴露 webhook URL）；④“组合/工作流”：定时跑脚本先判断是否有新活（如拉 Intercom 过去 30 分钟的更新），没有就跳过，只在有真实工作时唤醒 agent，最省 token。
5. agent 三阶段：收集信号并排序 → 执行 → 验证；复杂高风险任务拆成 orchestrator、各自在 worktree 并行的 executor、以及附证据到 PR 的 verifier；结果回写契约文档。
6. verifier 是循环的前提：用 Playwright CLI 录视频/截图作证据、用 Crabbox 这类远程沙箱并行测试；已打包成 verifier-setup skill，在 GitHub 仓库。
7. “进化循环”：每 5–10 次运行触发一次专门会话，输入当前配置、历史日志与原始对话，让 agent 改契约、清理过期状态、把重复动作写成脚本（支持循环就是这样自己生成了程序化触发器）。
8. 工具：Loopery（开源）可管理契约、触发器、状态、原始运行日志、仪表盘和进化运行（界面上以蓝点标记），并有模板（doc maintainer、react doctor、清理技术债），可复制提示词到自己仓库生成 loops 目录。

## 提到的工具/链接
- Loopery（GitHub，开源，见视频描述；字幕未给出准确拼写，以官方链接为准）、react-doctor、Playwright CLI、Crabbox、Intercom、Claude Code loop/schedule、Codex automation、verifier-setup skill

## 是否值得细看
值得，是目前较完整的“生产级循环”设计清单；尤其“先脚本判断再唤醒 agent”和“进化循环”两点可立刻采用。约 18 分钟。

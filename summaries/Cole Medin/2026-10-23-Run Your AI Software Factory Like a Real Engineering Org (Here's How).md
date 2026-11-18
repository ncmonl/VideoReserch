# Run Your AI Software Factory Like a Real Engineering Org (Here's How)

- 视频链接：https://www.youtube.com/watch?v=tNKmMhiOw9w
- 频道：Cole Medin
- 发布日期：2026-10-23
- 字幕：en-orig（原语言自动字幕，已完整获取）
- 文字稿：[txt/tNKmMhiOw9w.txt](../../txt/tNKmMhiOw9w.txt)
- 备注：与 Port 合作（赞助）视频

## 一句话概述
Cole 以 Port 平台为例，说明 AI 软件工厂规模化到企业级后需要在外面包一层"护栏、上下文、可观测性"的 harness：技能/Agent 注册表、Context Lake、Scorecard 标准和自动化控制（workflow），同时保持自己的核心工程循环不变。

## 核心要点
1. **核心工程循环（回顾）**：先和 Agent 规划下一个 release（PRD，可拆成 10–20 张 ticket）→ 自动拆 issue 并做依赖映射 → cron 定时触发循环，按优先级/依赖挑下一个 issue → plan、implement、validate（像用户一样走完整用户旅程测试）→ 另起 Agent 做 PR code review → CI 与评审都绿才合并到 staging 分支 → 批量验证，问题作为新 issue 回灌，满意后上线。每一步都由精细的 skill 驱动。
2. **为什么需要外层 wrapper**：工厂数量多、应用多时，需要护栏、业务上下文和可观测性；且 Agent 常借用人的 GitHub 凭据，出问题难分辨是工程师还是 Agent，所以 Port 给 Agent 分配独立身份和所有者。
3. **组件一：Skill 与 Agent Registry**：所有 skill 集中存放、版本化、有 owner 和发布状态（认证、驳回、弃用等生命周期）；"版本数过多"说明各工厂的 skill 漂移了，应尽量只维护一个版本并从注册表分发。Agent 是工厂中的角色（planner、backlog splitter 等），登记使用的平台（Claude Code / Codex / Pi，或 Vertex AI、Bedrock）、模型、权限与审批状态。
4. **组件二：Context Lake**：工厂流程本身不含业务上下文。接入 GitHub、CI、Jira、Slack、SharePoint 等，让 Agent 知道仓库归属、服务等级、是否需要人工审批（爆炸半径）、模板、仓库就绪度等。规划阶段通过 Port MCP server 拉取这些信息再写 PRD。
5. **组件三：Scorecard（标准）**：衡量仓库是否"可以变成自治工厂"——是否有 owner、README、PR 模板、CI workflow、main 上 CI 是否通过；分 bronze/silver/gold。每次 PR 合并都会按标准打分。
6. **组件四：Controls / Workflow**：演示 CI 被故意搞坏后，Port 检测到分数从 gold 降到 silver，触发 workflow 提议创建 GitHub issue，人工一键批准，工厂下一轮自动修复并合并，分数恢复 gold——人只需快速审批，其余自我改进。前提是 CI 足够完善，绿灯代表应用健康。
7. **实例**：用该组合在两天内、PRD 之后完全免手动做出一个团队知识库 RAG 应用（带来源引用），共 20 个 PR。
8. **理念转变**：Cole 早期做的是"暗工厂"（无人参与、直接上线、可自改 harness），现在刻意加入人在环：前期规划、staging 验证、标准审批；自治要"合理"，信任后再逐步取消人工环节。
9. **给入门者的建议**：刚开始只做核心循环，保持简单；规模化时才需要注册表和 Context Lake。

## 提到的工具/链接
- Port（Port 平台，免费 15 席位，描述中有链接；本视频为合作推广）、Port MCP server
- Claude Code、Codex、Pi（Agent 平台）；GCP Vertex AI、AWS Bedrock
- GitHub、CI、Jira、Slack、SharePoint
- Cole 之前介绍软件工厂架构的视频（描述/卡片中）

## 是否值得细看
**视情况**。若你在规模化运行多个 AI 软件工厂或做企业落地，Skill/Agent 注册表、Context Lake、Scorecard 的思路值得借鉴；但本视频带明显的 Port 产品推广，且不换平台也能参考概念。个人开发者看前半段的核心循环回顾与"人在环"理念即可。

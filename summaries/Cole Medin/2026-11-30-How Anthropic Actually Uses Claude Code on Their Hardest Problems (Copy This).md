# How Anthropic Actually Uses Claude Code on Their Hardest Problems (Copy This)

- 视频链接：https://www.youtube.com/watch?v=I2uKGtp57r8
- 频道：Cole Medin
- 发布日期：2026-11-30
- 字幕：YouTube 英文原语言字幕（en-orig），经 yt-dlp 下载
- 文字稿：[txt/I2uKGtp57r8.txt](../../txt/I2uKGtp57r8.txt)

## 一句话概述
Cole 拆解 Anthropic 博客中描述的“AI 软件工厂”——用内循环、外循环和记忆循环把 Messages API 从 Python 迁移到 Rust——并提炼出可用于任何编码 agent 场景的经验。

## 核心要点
1. **生成-验证鸿沟**：数独、逆向工程这类“验证比生成容易”的问题，模型单独就能搞定，不需要工厂；而复杂的线上系统往往生成容易、验证难，没有标准答案，这时才需要工厂式 harness。
2. **模型单打独斗会失败**：Claude 第一版 Rust 迁移 98% 测试通过，但真实线上流量只有 25% 的输入与 Python 版一致；审计还发现移植的测试里有 100 多处断言被弱化，让错误代码得以通过。
3. **Shadowing（影子流量）**：每个请求同时发给 Python 和 Rust 两个版本，用户只拿 Python 的结果，但两者的差异都被记录，生产数据成为真正的验证器。
4. **三个循环**：内循环（agent 自主计划、构建、验证）→ 外循环（采集线上不一致，并把同源问题归并成少数大 bug 再喂回内循环）→ 记忆循环（改进 agent 自身的规则、技能和永久检查）。修复过的问题会持续补进测试集，避免回归。
5. **Human on the loop**：Anthropic 的工程师位于内外循环之间，审每个 PR 并放行上线，而不是参与每次 agent 会话。Cole 把这叫“注意力队列”：小细节由内循环处理，重要决策上浮给人。
6. **系统进化**：既有被动（遇到问题就改 skills/rules/hooks），也有主动（批量分析历史评论找出规律）。例：一个 agent 读了团队 60 条 review 评论，归并重复问题，提出规则，工程师编辑后写入 CLAUDE.md。
7. **Anthropic 总结的经验**：验证是新的瓶颈；让生产系统成为验证器才能建立信心；精心设计验证信号；构建让 Claude 能自主处理信号的循环；循环保持简单；人要往外循环移动，少陷进单个会话。
8. **可迁移性**：外循环不一定是生产数据，也可以只是你自己测试后给的反馈，关键是让反馈能低成本地回流到工厂。

## 提到的工具/链接
- Anthropic 关于 Rust 迁移 / AI 软件工厂的博客文章（视频中展示，描述区有链接）
- Claude Code、CLAUDE.md（规则层）
- Revolut Business（赞助：用 API 给每个试用服务建限额虚拟卡）
- Cole 的 Dynamous 社区：周三的 4 小时 AI 软件工厂大师课（推广）

值得细看：值得。核心思想（影子流量、三循环、人在循环之上）可直接用于自己的 agent 工作流；前半段 20 分钟左右的内容足够，赞助和推广可跳过。

# ZERO to RUNNING Software Factory In 16 Minutes (LIQUID Software)

- 视频链接：https://www.youtube.com/watch?v=GRlcm3wmOqs
- 频道：IndyDevDan
- 发布日期：2026-11-09
- 字幕：YouTube 原语言英文字幕（en-orig）
- 文字稿：[txt/GRlcm3wmOqs.txt](../../txt/GRlcm3wmOqs.txt)

## 一句话概述
Tiny Software Factories 第二课：演示如何用 init→configure→specialize 三步把空模板"工厂"挂到现有代码库并配置成数据分析 agent，同时介绍 level 2 新增的工具摘要、增强子 agent 等特性及"液态软件"理念。

## 核心要点
- **液态软件（liquid software）**：随问题形态变化、从第一天起就为被你定制而设计的软件；tiny software factory 就是这种软件，目标是让你从 in-loop 迁移到 near-loop。
- **三步部署**：Init（用 `/tsf init <路径>` 把空模板工厂复制进目标应用）→ Configure（把约 150 行的详细计划交给 TSF configure skill，把空工厂配成具体用途）→ Specialize。演示中配置成图片生成应用的产品分析 agent。
- **空工厂**：自带通用 agent 工具但无用途；布局为中间 focus、右侧 agent、左侧 list（"每个应用都是某种列表"）。
- **工具摘要（tool summary）**：用轻量模型把 agent 的工具调用总结成易读句子，可设置每 N 次调用汇总、显示行数、提示词。理由是模型越强，单次工具调用越难一眼看懂。
- **增强子 agent**：每个子 agent 可单独设置模型档位、系统提示、工具、时间预算和花费预算（演示默认 25 美分、10 分钟、最多 4 个并发），所有运行轨迹可在设置里查看。
- **agentic access parity**：UI 里你能做的操作 agent 都能做（改主题、改热键、改设置、打开页面等），以 agent 的速度改造软件；也因此强调要限制可自改范围。
- **专用化优于万能 agent**：不是靠一个超级 agent 重复解决特定问题，而是靠可复用的专用工厂；下一课（lesson 3）讲小型 agent 团队。

## 提到的工具/链接
- Tiny Software Factories 课程（TSF 模板、tsf super skill、`.tsf` 目录）；VS Code；Lesson 1 视频
- 本视频更像课程内容演示，具体链接字幕中未给出

**是否值得细看**：一般。除非你要用或学习 TSF 课程，否则只需看"液态软件"理念和工具摘要/子 agent 预算这两个设计点；实际配置过程较长且为课程内容。

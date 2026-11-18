# Build Your Own Company Wiki with AI Search (Full Tutorial)

- 视频链接：https://www.youtube.com/watch?v=DNuD3Ia8qHM
- 频道：Dave Ebbelaar
- 发布日期：2026-09-25
- 字幕：en-orig（原语言字幕，已完整获取）
- 文字稿：[txt/DNuD3Ia8qHM.txt](../../txt/DNuD3Ia8qHM.txt)

## 一句话概述
用 Fuma Docs 搭建文档站，接入 Sanity 做内容管理与语义搜索，再加一个“Ask the Handbook”AI 聊天组件，全程让编码代理完成，做出一套可卖给中小企业的公司知识库。

## 核心要点
1. 架构：Fuma Docs（开源文档框架，页面是带 front matter 的 Markdown，自带深浅色、Cmd+K 搜索、复制为 Markdown 等）负责前端；Sanity 负责内容管理和向量化；再叠加自定义聊天组件。
2. 教学方式是“克隆现成示例、改造”而不是从零开始：git clone 他的 company knowledge base 仓库 → npm install → 复制 .env.example 为 .env → npm run dev，访问 localhost:3000/login 用演示密码进入。
3. 每个页面 front matter 里有 title、description、owner，让员工知道该找谁；可以直接对编码代理（他用 Glido 语音输入）说“新增一个 research 部门并创建文档”，就能自动生成目录和负责人。
4. 接入 Sanity：创建项目、生成 developer 令牌，填入 Project ID 与 API key；运行 npm run sanity setup / import / status 导入内容；把环境变量 content source 切到 Sanity 后，站点就从云端数据集读取而非本地 Markdown。
5. npm run studio 可在本地 (3333 端口) 打开 Sanity Studio，npx sanity deploy 部署托管版，非技术同事可在网页上编辑并发布，网站刷新即更新；也可通过 Sanity MCP server 让同事在 Claude/ChatGPT 里直接维护内容。
6. Sanity 自动生成 embeddings，实现语义搜索：关键词搜 “computer” 找不到“laptop 丢失”的页面，语义/混合搜索能找到，他推荐混合搜索。免费 60 天试用（描述区链接，无需信用卡）。
7. “Ask the Handbook” 组件：需额外配一个 LLM API key（示例用 OpenAI，也可换 Claude 或 Ollama 本地模型）；回答会流式输出、列出检索的页面并附链接，聊天记录存在本地无需数据库，还能回答“谁负责财务”这类问题。
8. 商业角度：这套方案可卖给还在用 Word/SharePoint 的本地企业；上线前还需自行做部署和用户认证（如 Google Workspace 登录），视频未涉及。

## 提到的工具/链接
- Fuma Docs、Sanity（Studio、CLI、MCP server、embeddings）、Next.js/Node.js、Cursor、OpenAI API、Ollama、Glido；描述区有教程文档页、GitHub 示例仓库、Sanity 60 天试用链接和免费 proposal 模板

## 是否值得细看
值得。想快速搭内部知识库或做 RAG 站点（或作为接单作品）的话，这是可直接复现的完整流程，约 40 分钟；只关心概念的话看 Sanity 和语义搜索对比那两段即可。

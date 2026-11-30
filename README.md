# iOS -> AI 40天转型计划

> 起点：10年 iOS 开发（Swift/ObjC），Python 零基础
> 终点：AI 应用工程师（RAG + Agent + 端侧 CoreML）
> 每天 4-5h | 先手写原理，再上框架 | 所有项目绑定 iOS 背景

## 进度看板

| 周 | 主题 | 里程碑 | 状态 |
|---|------|--------|------|
| W1 (Day01-07) | Python 零基础 -> LLM API | CLI 对话 + 结构化抽取 | 未完成 |
| W2 (Day08-12) | 提示词工程 + M1 | iOS 资讯智能简报 | 未完成 |
| W3 (Day13-17) | 手写 RAG（无框架） | mini-RAG + 混合检索 | 未完成 |
| W4 (Day18-22) | LangChain 工程化 + M2 | iOS/Swift 知识库问答 | 未完成 |
| W5 (Day23-27) | Agent + LangGraph | 带记忆的多工具 Agent | 未完成 |
| W6 (Day28-32) | MCP + 多智能体 + 端侧调研 | MCP Server + 选型报告 | 未完成 |
| W7 (Day33-37) | 评估 + FastAPI + CoreML 真机 | 部署服务 + iPhone 端侧推理 | 未完成 |
| W8 (Day38-40) | M3 毕业项目 + 作品集 | AI iOS 开发助手（端云混合） | 未完成 |

## 40天每日索引

| Day | 课题 | 代码目录 | 日志 |
|-----|------|----------|------|
| 01 | Python 环境 + 变量/类型/IO | day01-python-basics/ | logs/day-01.md |
| 02 | 控制流 + 列表/字典 | day02-control-flow/ | logs/day-02.md |
| 03 | 函数 + 模块 + 异常处理 | day03-functions-modules/ | logs/day-03.md |
| 04 | 类 + 类型注解 + Pydantic | day04-classes-pydantic/ | logs/day-04.md |
| 05 | async/await + HTTP 并发 | day05-async-http/ | logs/day-05.md |
| 06 | 第一个 LLM API + 流式输出 | day06-llm-api/ | logs/day-06.md |
| 07 | 结构化输出 + W1 复盘 | day07-structured-output/ | logs/day-07.md |
| 08 | 提示词两原则 + 角色设定 | week02-prompt-m1/ | logs/day-08.md |
| 09 | CoT / Few-shot / 模板化 | week02-prompt-m1/ | logs/day-09.md |
| 10 | 文本转换模式 + 多模态图像理解 | week02-prompt-m1/ | logs/day-10.md |
| 11 | M1 架构设计 | week02-prompt-m1/ | logs/day-11.md |
| 12 | M1 完成：iOS 资讯智能简报 | week02-prompt-m1/ | logs/day-12.md |
| 13 | 嵌入模型 + 余弦相似度 | week03-rag-from-scratch/ | logs/day-13.md |
| 14 | 文档分块策略 | week03-rag-from-scratch/ | logs/day-14.md |
| 15 | 向量库（Chroma 本地） | week03-rag-from-scratch/ | logs/day-15.md |
| 16 | 完整 RAG 链路 + 引用溯源 | week03-rag-from-scratch/ | logs/day-16.md |
| 17 | 混合检索 BM25 + RRF | week03-rag-from-scratch/ | logs/day-17.md |
| 18 | LangChain 上手 | week04-langchain-m2/ | logs/day-18.md |
| 19 | 可配置检索链 + 重排 | week04-langchain-m2/ | logs/day-19.md |
| 20 | M2 设计：iOS/Swift 知识库 | week04-langchain-m2/ | logs/day-20.md |
| 21 | M2 问答链路实现 | week04-langchain-m2/ | logs/day-21.md |
| 22 | M2 完成：iOS 知识库问答 | week04-langchain-m2/ | logs/day-22.md |
| 23 | ReAct 手写 Agent 循环 | week05-agent/ | logs/day-23.md |
| 24 | Function Calling + 多工具 | week05-agent/ | logs/day-24.md |
| 25 | smolagents 对照学习 | week05-agent/ | logs/day-25.md |
| 26 | LangGraph 状态图 | week05-agent/ | logs/day-26.md |
| 27 | 记忆系统（短期/长期/用户画像） | week05-agent/ | logs/day-27.md |
| 28 | MCP 协议与 SDK | week06-mcp-ondevice/ | logs/day-28.md |
| 29 | 第一个 MCP Server | week06-mcp-ondevice/ | logs/day-29.md |
| 30 | MCP 资源与调试 | week06-mcp-ondevice/ | logs/day-30.md |
| 31 | 多智能体协作 | week06-mcp-ondevice/ | logs/day-31.md |
| 32 | 端侧 AI 调研（CoreML/MLX/Foundation Models） | week06-mcp-ondevice/ | logs/day-32.md |
| 33 | 评估集构建（RAGAS 思路） | week07-eval-deploy/ | logs/day-33.md |
| 34 | RAGAS 自动化评估 | week07-eval-deploy/ | logs/day-34.md |
| 35 | FastAPI 服务化 + Docker | week07-eval-deploy/ | logs/day-35.md |
| 36 | CoreML 模型转换 + iPhone 真机推理 | week07-eval-deploy/ | logs/day-36.md |
| 37 | 端云混合架构 | week07-eval-deploy/ | logs/day-37.md |
| 38 | M3 流水线骨架 | week08-m3-graduation/ | logs/day-38.md |
| 39 | M3 接入 MCP + iOS 客户端 | week08-m3-graduation/ | logs/day-39.md |
| 40 | 作品集包装 + 简历 + 投递 | week08-m3-graduation/ | logs/day-40.md |

## 三个里程碑项目

| 项目 | 一句话 | 差异化 |
|------|--------|--------|
| M1 | iOS 开发资讯智能简报 | 绑定 iOS 生态，自动化信息筛选 |
| M2 | iOS/Swift 知识库问答 | 10年经验 RAG 化，带引用溯源 |
| M3 | AI iOS 开发助手 + 端侧 Demo | Agent + MCP + CoreML 端云混合 |

## 快速开始
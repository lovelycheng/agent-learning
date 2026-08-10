# Mission: 在企业 Java 后端系统里落地 Agent 能力

## Why
我是电商微服务团队的 Java 后端工程师。AI Agent 正在从"聊天工具"变成"能干活的后端系统组件"——我的目标是把 Agent 能力真正落到我们现有的 Spring Boot 微服务体系里，而不是停留在 demo 层面。

## Success looks like
- 能用 Spring AI（或等价框架）在我们的项目里搭出一个能调用内部 REST/Feign 接口的 Agent（Function/Tool Calling）
- 理解并能在 Java 侧实现/消费 MCP Server，把现有微服务能力暴露给 Agent
- 掌握 Agent 的核心架构循环（LLM → 工具调用 → 结果反馈 → 再推理），能解释和排错
- 能判断一个业务场景适不适合用 Agent、该用哪种模式（单 Agent 工具调用 / RAG+工具 / 工作流编排）
- 能给出一个可上线的最小生产方案（权限、超时、成本、观测）

## Constraints
- Java 8 + Spring Boot 2.x 为主栈；Spring AI 需要更高版本 JDK 的部分可作为独立新模块验证
- 工作时间内碎片化学习，以"项目驱动"为主——课围绕一个真实可跑的小项目展开
- 有现成 MCP MySQL 数据库可用来做 Tool Calling 的练手对象（ec-vehicle / mss_vehicle_coupon 等）
- 不想从零学 Python 生态，优先 Java 侧方案；Python 框架（LangGraph 等）只做概念了解

## Out of scope
- 多 Agent 协作框架的深水区（AutoGen 群体智能等）
- 模型训练 / 微调 / 推理优化
- 前端 AI 交互形态（Chat UI 等）

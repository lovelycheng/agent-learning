# Agent Learning — Resources

## Knowledge

### 核心概念与架构
- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)
  目前业界公认的 Agent 工程最佳实践。明确区分 workflow 与 agent，强调"从最简单的方案开始"。Use for: 判断该用哪种模式、避免过度设计。
  📖 **中英文对照版已整理**：`reference/building-effective-agents.html`
- [OpenAI — A Practical Guide to Building Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
  落地视角的指南：什么时候该建 agent、怎么设计 tools、guardrails。Use for: 生产落地 checklist。
- [ReAct 论文 (Yao et al., 2022)](https://arxiv.org/abs/2210.03629)
  Reasoning + Acting 的原始论文，理解"思考-行动-观察"循环的源头。Use for: 理解 Agent 循环的本质。

### Java / Spring 生态
- [Spring AI 官方文档](https://docs.spring.io/spring-ai/reference/)
  Java 侧落地 LLM/Agent 的事实标准。Use for: ChatClient、Tool Calling、MCP 客户端的 API 用法。
- [MCP 官方文档 — modelcontextprotocol.io](https://modelcontextprotocol.io/)
  Model Context Protocol 规范与 SDK。Use for: 理解 MCP 架构（Host/Client/Server）、写 MCP Server。
- [Spring AI MCP 文档](https://docs.spring.io/spring-ai/reference/api/mcp.html)
  Spring AI 的 MCP Server/Client starter 用法。Use for: 在 Spring Boot 里写 MCP Server。

### 工具调用原理
- [OpenAI Function Calling 指南](https://platform.openai.com/docs/guides/function-calling)
  Tool/Function Calling 的机制细节（schema、并行调用、finish_reason）。Use for: 理解 LLM 如何"决定"调工具。

## Wisdom (Communities)

- [r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/) — 高信号 Agent/LLM 工程讨论区。Use for: 看业界真实落地经验、踩坑。
- [LangChain / Spring AI GitHub Discussions](https://github.com/spring-projects/spring-ai/discussions) — Spring AI 官方讨论区。Use for: Java 侧具体 API 问题。
- [MCP GitHub (modelcontextprotocol/servers)](https://github.com/modelcontextprotocol/servers) — 官方参考实现集合。Use for: 看别人怎么写 MCP Server。

## Gaps
- 暂无中文高质量的 Spring AI + MCP 生产落地实战文章（大部分是 demo 级）。需要时在社区补。

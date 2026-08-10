# agent learning 

地址：https://www.anthropic.com/engineering/building-effective-agents

agentic systems ：

都是 智能体系统，在架构上有两种实现：

- LLM 自己动态的控制流程和工具的使用。agent

- LLM 和工具通过预定义代码路径 编排起来的系统 workflow

本质上是通过 延迟、cost 和 任务表现 之间的tradeoff。就是 简单的问题其实都不需要agentic system。只有实际需要这么多复杂度的时候才考虑引入agent系统。

workflows 提供更多的确定性和一致性。

agents 模式 更多的灵活性和模型驱动决策



**however, optimizing single LLM calls with retrieval and in-context examples is usually enough. 是什么意思？**

优化单次 调用LLM 解决问题的两种方式：

- 在调用之前retrieve 足够的信息
- 在提示词里面增加 示例，llm会根据示例去判断。提高准确度。



> 

## 框架

1. 直接的LLM api调用
2. claude code的sdk
3. 常见的其他的agent构建工具

building block : 基础的agentic system的构建块，检索（retrieve ）+ 工具（tools）+ （记忆胸痛）增强的LLM。



tailoring these capabilities to your specific use case 

> 针对特定使用场景的各种功能的缝合

ensuring they provide an easy, well-documented interface for your LLM

> 保证提供一个易用的足够文档的接口 给LLM （MCP 协议）



### workflow

固定的一些固定的步骤组成的一个工作流程，相对来说确定性更高。LLM根据指定的步骤处理上一步骤的输出，直到整个任务完成。

1. 提示链（Prompt chaining）拆分任务
2. routing
   1. 路由任务到不同的LLM
3. 并行化
4. 编排者-工作者
5. 评估者+优化者

Agents：

在循环中基于环境的真实反馈（ground truth）决定使用什么工具

工具的设计备忘：

工具本身的设计，和提示词一样重要。




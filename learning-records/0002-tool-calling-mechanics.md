# 已掌握：Tool Calling 机制（消息流 + 工具定义）+ 待巩固点

用户完成了第 0002 课两个动手任务：

**任务 1（写工具定义 JSON，search_user_coupons）**：
- 结构直觉正确：知道要 name/description/parameters、userId 加格式说明、主动写了 additionalProperties: false 和 required。
- 语法有 4 处错误：parameter 漏 s；parameters 的 type 应为 object 而非 string；required/additionalProperties 误嵌进 properties 内；addiitionProperties 拼写。均为"手生"型错误，非概念错误。
- 模型视角的 description 初版不达标：未说明输出内容与边界（含不含已用/过期券）、夹带实现细节（"按数据库自然排序"）、格式描述含糊（"正常19位"）。经 review 后理解到位。
- 对"userId 该由模型填还是代码注入"（官方最佳实践第 3 条）能听懂，但是否内化为设计直觉待观察。

**任务 2（凭记忆默写 role 序列）**：
- 流程完全正确（请求→tool call→执行→回传→再循环→最终回答）。
- **关键缺口**：不知道 LLM 输出的消息（tool_calls、最终回答）role 都是 assistant——把 tool call 当成了独立 role。已纠正：6 条序列 user→assistant→tool→assistant→tool→assistant。
- 主动追问"role 有哪些枚举、在哪看"——已讲清：role 定义在各家 API 的消息结构层（OpenAI: system/developer/user/assistant/tool；Anthropic 只有 user/assistant），不属于 function calling 规范。用户对"规范分几层、各管什么"有持续兴趣（此前问过 JSON Schema vs 厂商格式 vs MCP 分层）。

**Implications**：
- 第 0003 课（Java 侧真实跑通循环）可以放心动手；讲到 Spring AI 消息模型时，用 Message 接口的实现类（UserMessage/AssistantMessage/ToolResponseMessage）对应 role 序列，正好闭环巩固任务 2 的缺口。
- 用户的语法错误集中在 JSON Schema 嵌套层级——第 0003 课用 @Tool 注解自动生成 schema 后，可让他对比"手写的"与"框架生成的"，既纠语法又建立对框架的信任。
- description 打磨（intern test、输出说明、边界说明）是持续训练点，后续每写一个真实工具都按这套 checklist review。
- 追加 Q&A（同日）：用户追问①OpenAI 格式 Anthropic 能否直接用（不能：input_schema 改名、无 type 包装、无 strict，内层 JSON Schema 不变——分层模型再次巩固）；②"输出数据的状态枚举该放哪"——用户自发意识到"输出枚举不属于输入 schema"（关注点分离的直觉很好），已讲清三种放置位置（工具 description / system prompt 共享词汇表 / 输出自描述字段）及取舍；③进一步追问"为什么工具规范没有返回值描述（类比代码 function 的返回类型）"——已讲清：input schema 本质是"对模型生成行为的机器约束"（模型是参数的生产者），输出侧模型只是读者、靠 key 命名+文案软表达；MCP 2025-06-18 起有 outputSchema/structuredContent，但面向 client 强类型消费而非模型理解。用户已开始自发用"模型视角"审视设计，且能把 LLM 概念映射回 Java 类型系统做类比，抽象迁移能力强。

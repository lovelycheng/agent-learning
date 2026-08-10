---
name: bilingual-reference
description: 把英文技术资料做成中英文对照 HTML 参考文档（agent-learning 工作区约定格式）。触发：提供英文文章 URL 要求中英对照/双语版。
---

# 中英文对照参考文档生成

将一篇英文技术文章/文档做成精美的中英文对照 HTML 参考文档，放入当前学习工作区的 `reference/` 目录。

## 触发场景

用户提供英文资料 URL（或粘贴英文原文），希望做成中英文对照版、双语对照、中英对照 reading material。

## 步骤

1. **抓取原文**：用 web_fetch 获取用户给的 URL 内容。若用户直接粘贴文本则跳过。
2. **复制模板**：以 `agent-learning/assets/bilingual-reference-template.html` 为骨架（若学习工作区不在 `agent-learning/`，先定位含 `MISSION.md` + `reference/` 的目录）。
3. **抓取正文图片**：文章里的架构图/示意图必须保留。web_fetch 只给文字，需用 `curl` 拉原始 HTML，用 grep 提取 `<img>` 的真实 CDN 地址（注意 Next.js 站点是 `/_next/image?url=...` 包装，要 urldecode 出真实地址），按出现顺序下载到 `reference/images/` 本地目录，并用 `<figure class="diagram"><img src="images/xxx.png"><figcaption>中英图注</figcaption></figure>` 插入对应小节。**不要引用远程 URL**（会失效），必须本地化。
4. **逐段对照翻译**，遵守模板中的格式约定：
   - 每个语义段落一个 `<div class="pair">`：`<p class="zh">` 中文在上，`<p class="en">` 英文原文在下
   - 列表项用 `<li class="pair">` + `<span class="zh">`/`<span class="en">`
   - 关键术语首次出现用 `<span class="term">English（中文）</span>`，之后保留英文原词
   - 章节标题格式：`<h2>English Title · 中文标题</h2>`
   - 重点建议/注意事项用 `.callout` 块（zh 上 en 下）
   - **覆盖全文，不得省略章节**；导航栏、页脚、新闻订阅等站点装饰内容除外
   - 翻译原则：技术准确优先；代码、API 名、产品名、协议名一律不译
5. **保存**到 `reference/{{dash-case-name}}.html`，引用 `../assets/lesson.css`。
6. **登记资源**：在工作区的 `RESOURCES.md` 对应条目下追加一行：`📖 **中英文对照版已整理**：\`reference/xxx.html\``；若该资源尚未登记，则先按 RESOURCES 格式新增条目。
7. **打开文档**：用 `start`（Windows）/ `open`（macOS）在浏览器打开给用户。
8. **简要汇报**：说明文档位置、涵盖哪些章节、指出对当前学习目标最有价值的 1-2 个小节。

## 质量标准

- 与既有对照文档（如 `reference/building-effective-agents.html`）视觉与结构一致
- 打印友好（继承 lesson.css 的 Tufte 风格排版）
- 术语前后一致，并与工作区已有 glossary / 课程内容对齐

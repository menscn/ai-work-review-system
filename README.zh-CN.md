# AI 工作记录与复盘系统

[![License: PolyForm Noncommercial](https://img.shields.io/badge/license-PolyForm%20Noncommercial-blue.svg)](LICENSE)
[![Skill](https://img.shields.io/badge/type-Agent%20Skill-111827.svg)](SKILL.md)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](scripts/validate_skill.py)
[![Changelog](https://img.shields.io/badge/changelog-available-059669.svg)](CHANGELOG.md)
[![Language](https://img.shields.io/badge/language-English%20%7C%20%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-black.svg)](README.md)

[English](README.md) | [简体中文](README.zh-CN.md)

AI 工作记录与复盘系统是一个一次性的 agent skill，用来构建本地 Markdown LLM Wiki 工作知识库。它负责创建 workspace、运行规则、工作流、索引、模板、日志和 handoff 说明。交接完成后，生成的 workspace 会通过 `AGENTS.md`、`index.md`、`log.md` 和 `80_技能与规则/` 自行接管日常运行。

这不是日常聊天提示词，而是一个用于创建 AI 可操作工作知识库的 builder skill。

## 安装

使用兼容 agent-skills 的安装器：

```bash
npx skills add https://github.com/menscn/ai-work-review-system
```

也可以把本仓库复制到你的本地 skills 目录，确保你的 AI agent 能发现 `SKILL.md`。

## 使用方式

对你的 AI agent 说：

```text
Use $ai-work-review-system 帮我构建并交接一套本地 AI 工作记录与复盘系统。
```

这个 skill 会引导 agent 创建运行时 workspace。交接完成后，日常工作应该使用生成出来的 workspace 规则，而不是继续依赖这个 builder skill。

## 它会构建什么

生成的 workspace 遵循本地 LLM Wiki 模式：

- `00_收件箱/`：原始材料和待审 AI 输出入口。
- `10_每日记录/` 到 `70_每日复盘/`：编译后的工作 wiki 页面。
- `80_技能与规则/`：运行期 schema、工作流、检查、模板和记忆。
- `AGENTS.md`：未来 AI 会话遵循的运行契约。
- `index.md`：workspace 的导航入口。
- `log.md`：append-only 操作日志，用于记录 ingest、query 保存、lint、归档、修复、迁移和规则升级。

## 核心价值

- 原始材料保持不可变，始终作为 source of truth。
- AI 生成内容进入正式目录前必须经过审核门槛。
- 后续 AI 会话可以读取 workspace 规则继续工作，不再依赖这个 skill。
- 日终复盘、待办提取、决策沉淀和知识维护变成可重复流程，而不是散落在聊天记录里。
- 可选 Git 留痕，用于审计已确认的重要变更。

## 场景化教程

### 场景 1：创建个人工作复盘系统

当你想要一个干净的本地框架，用来管理每日记录、项目、任务、AI 输出和复盘笔记时使用。

提示词：

```text
Use $ai-work-review-system 帮我在 ./my-workspace 构建并交接一套本地 AI 工作记录与复盘系统。
```

能带来的价值：

- 得到一套可直接使用的 workspace，包含目录、索引、运行规则和日志。
- 得到清晰的 handoff 说明，后续 AI 会话知道要遵循 `AGENTS.md`。
- 即使删除这个 builder skill，生成出的 workspace 仍可继续运行。

### 场景 2：把混乱材料变成可维护知识库

当 workspace 已经存在，并且你把会议纪要、文档、链接或 AI 草稿放进 `00_收件箱/` 后使用。

在生成的 workspace 里对 AI 说：

```text
遵循 AGENTS.md，把收件箱里的新材料 ingest 到 wiki 中。
```

能带来的价值：

- 原始材料不会被改写。
- AI 会创建或更新项目页、领域页、待办页或复盘页。
- 重要结论会保留来源路径。
- 产生持久修改时，会更新 `index.md` 和 `log.md`。

### 场景 3：下班前日终复盘

每天结束工作前使用，把当天活动整理成决策、待办、风险和第二天重点。

在生成的 workspace 里对 AI 说：

```text
遵循 AGENTS.md，我今天准备结束工作了，帮我复盘今天并准备明天重点。
```

能带来的价值：

- 得到简洁的日终复盘计划。
- 区分人类待办和 AI 可提前准备的任务。
- 待审 AI 输出继续留在审核门槛内。
- workspace 通过索引和日志保持可导航、可追踪。

## 许可证

本仓库是 `source-available`，不是严格意义上的开源项目。

- 允许个人非商业学习、研究和内部试验。
- 未经书面授权，不允许商业使用。
- 当前许可条款见 [LICENSE](LICENSE)。

商业使用包括但不限于销售、打包分发、咨询交付、付费培训、SaaS 集成，或用于直接产生收入的内部业务场景。

## 更新日志

见 [CHANGELOG.md](CHANGELOG.md)。

## 商业授权

如果你希望在公司、付费产品、咨询交付、培训业务或其他商业场景中使用本项目，请联系作者(menscn@163.com)获取单独授权。

## 支持项目

如果这个项目帮你节省了时间，可以通过下面的方式支持后续维护：

**微信赞赏**

![微信赞赏](assets/sponsor/wechat-pay.png)

**支付宝**

![支付宝](assets/sponsor/alipay.jpg)

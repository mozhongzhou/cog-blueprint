# cog-blueprint

**个人认知伙伴系统蓝图：架构、配置与治理。**

把一个长期认知增强 Agent（cognitive partner）从零搭起来所需要的全部设计思想、配置细节与治理方法。
不是聊天机器人调教指南，不是笔记软件教程——是一套**让 AI 助手随时间越来越懂你、让你的思考持续沉淀**的系统工程方法。

## 这套蓝图解决什么问题

通用 AI 助手有三个结构性缺陷：

1. **失忆**。每次会话从零开始，过去的经验、纠正、偏好不进入下一次。
2. **失真**。记忆混成一锅粥：结论和流水搅在一起，抄来的资料和自己的理解分不开。
3. **失范**。配置和规则散落在各处，改一处忘三处，文档与实际脱节没人发现。

COG（Cognitive Co-Evolution System）用四个组件正面解决它们：

- **双存储记忆**：结论性知识进知识库（Obsidian），过程性经验进过程记忆（Hindsight）。判别只问一句话。
- **外部感知**：搜索栈随时把前沿信息拉进认知回路。
- **能力层**：skills / tools / MCP 按需加载，新任务先查现成能力。
- **文档治理**：规则分层、变更留痕、文档与实际强制对齐。

同一个认知主体，两种交互节奏：**连续交互**（学习式高频追问）与**间断执行**（大活式长周期自治）。

## 你会在这个仓库里找到什么

- `docs/01-principles.md` — 架构红线不变量：11 条不可违反的设计原则
- `docs/02-architecture.md` — 顶层结构：组件、职责、数据流
- `docs/03-memory-model.md` — 双存储记忆模型：判别标准、写入门控、演化轨迹
- `docs/04-capability.md` — 能力层治理：skill/tool/MCP 的登记、加载与清理
- `docs/05-runtime.md` — 双运行时：任务判别、Task Contract、蜂群派工
- `docs/06-governance.md` — 文档治理：分层、文档先行、决策日志、三问检查单
- `docs/07-setup.md` — 从零搭建：每一步的配置文件与目录结构
- `docs/08-replication.md` — 复刻验收清单：十条可验证判据
- `templates/` — 可直接套用的模板（身份宪法、决策日志、Task Contract、工人简报）
- `templates/SOUL.sample.md` — 填好的虚构样例（看"填完长什么样"）
- `templates/config/` — 配置成品：config.yaml、Hindsight 配置与 bank 模板（复制-填空-启动）
- `skills/` — 起步技能包：4 个纪律 skill（记忆门控、能力首查、文档先行、蜂群派工），拷进 profile 即装
- `scripts/privacy_scan.py` — 隐私发布门禁（公开版，不含私人词表）
- `diagram/` — 可点击展开的交互式架构图

## 建立在哪些开源组件之上

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Agent 执行层（会话、工具调度、技能系统）
- [Hindsight](https://github.com/hindsight-ai) — 过程记忆层（经验、决策、认知变化）
- [Obsidian](https://obsidian.md) — 结论知识层（知识卡、双链图谱）

本蓝图不重复这些工具的官方文档。它给出的是**把三者组织成一个认知系统**的架构与配置方法。你也可以把同样的设计思想迁移到其他组件组合上。

## 许可

- `docs/`、`README.md`：[CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)
- `templates/`、`scripts/`：MIT（见 `LICENSE.md`）

欢迎贡献，规则见 `CONTRIBUTING.md`。

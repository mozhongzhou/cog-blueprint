# cog-blueprint

![docs license: CC-BY-4.0](https://img.shields.io/badge/docs-CC--BY--4.0-blue.svg)
![code license: MIT](https://img.shields.io/badge/code-MIT-green.svg)

**个人认知伙伴系统蓝图：一套使用 agent 的方法。**

> **English (short):** A method + template kit for turning an LLM agent into a long-term cognitive partner. Mechanics are the product; tools are swappable slots (Obsidian / Hindsight / Hermes Agent are the current reference implementations). It covers dual-store memory (conclusions vs. process), write gating, cognitive continuity, a single-source rule, dual runtimes, and a governance loop — with copyable templates, four starter skills, two end-to-end examples, 11 interactive diagrams, and a portability guide (`docs/09-portability.md`).

把一个长期认知增强 Agent（cognitive partner）从零搭起来所需要的全部设计思想、配置细节与治理方法。
不是聊天机器人调教指南，不是笔记软件教程——是一套**让 AI 助手随时间越来越懂你、让你的思考持续沉淀**的系统工程方法。

两条心法先立住：

1. **机制是本体，组件是插槽。** 判别、门控、演化、治理这些机制与工具无关；Hindsight、Obsidian 只是插槽的现役实现，随时可换、可迁移不丢认知（见 `docs/00-core-ideas.md`）。
2. **给模板，方便照抄。** 每个环节都有成品可抄：SOUL 模板、配置文件模板、记忆引导词、起步 skill 包、验收清单。

## 这套蓝图解决什么问题

通用 AI 助手有三个结构性缺陷：

1. **失忆**。每次会话从零开始，过去的经验、纠正、偏好不进入下一次。
2. **失真**。记忆混成一锅粥：结论和流水搅在一起，抄来的资料和自己的理解分不开。
3. **失范**。配置和规则散落在各处，改一处忘三处，文档与实际脱节没人发现。

六套机制正面解决它们：

- **双存储判别**：结论与过程分开存。判别只问一句话。知识层是插槽，Obsidian 只是它的现役渲染器。
- **写入门控**：低频高价值，四问过闸。记忆层是插槽，Hindsight 只是它的现役后端。
- **认知连续性**：旧认知留轨迹，纠错不抹史。
- **单份原则**：一个规则只活在一处。
- **双运行时**：连续交互与间断执行两种节奏，同一个认知主体。
- **治理闭环**：文档先行、能力首查、决策留痕。

同一个认知主体，两种交互节奏：**连续交互**（学习式高频追问）与**间断执行**（大活式长周期自治）。

## 不想搭全套？先抄这四件

即使不搭整套系统，下面四件单拎出来也有用：

- **写入门控四问** — 写入长期记忆前先过四问：该不该写、撞没撞禁项、写不写得自足、有没有少。见 `docs/03-memory-model.md` §5 与 `skills/discipline/memory-gate/SKILL.md`。
- **决策日志** — 一切拍板只追加地记流水。见 `templates/decision-log.template.md` 与 `docs/06-governance.md` §五。
- **Task Contract** — 大活开工先立约：目标、范围、禁改清单、验收四要素。见 `templates/task-contract.template.md` 与 `docs/05-runtime.md` §4.1。
- **验收看证据** — 完工看句柄（命令输出、路径、计数），不看自述。见 `docs/05-runtime.md` §4.2 与 `docs/08-replication.md`。

## 术语速查（给第一次读的人）

- **结论 / 过程**：结论是脱离当天语境仍成立的知识；过程是发生过的事。一句话判别，分进两个库。
- **插槽**：可替换的组件位。现役实现是 Obsidian（知识层）、Hindsight（记忆层）、Hermes Agent（执行层）、搜索栈（感知层）。
- **门控**：写入长期记忆前的过滤规则。命中禁项就不写。
- **单份原则**：一条规则只有一个权威出处，其他文档只写指针。
- **蜂群 / 主脑**：把大活拆给多个子代理并行做是蜂群；编排与验收的那个主体是主脑。
- **Runtime A / B**：连续交互（高频问答）与间断执行（长周期大活）两种节奏，共用同一个认知主体。

## 你会在这个仓库里找到什么

- `AGENT.md` — **给 agent 的开工手册**：读完即能给新领域配出一个 cog（懒人入口）
- `docs/00-core-ideas.md` — 核心思想：机制与插槽（方案本体，含换件指引与数据主权）
- `docs/01-principles.md` — 架构红线不变量：11 条不可违反的设计原则
- `docs/02-architecture.md` — 顶层结构：组件、职责、数据流
- `docs/03-memory-model.md` — 双存储记忆模型：判别标准、写入门控、演化轨迹
- `docs/04-capability.md` — 能力层治理：skill/tool/MCP 的登记、加载与清理
- `docs/05-runtime.md` — 双运行时：任务判别、Task Contract、蜂群派工
- `docs/06-governance.md` — 文档治理：分层、文档先行、决策日志、三问检查单
- `docs/07-setup.md` — 从零搭建：每一步的配置文件与目录结构
- `docs/08-replication.md` — 复刻验收清单：十条可验证判据（结构验收）
- `docs/09-portability.md` — 在其他 agent 框架上用这套方法：四插槽映射、纪律逐条翻译、硬约束边界
- `docs/10-evaluation.md` — 效果自测协议：探针集、四个可测指标、局限
- `templates/` — 可直接套用的模板（身份宪法、决策日志、Task Contract、工人简报、效果自测探针集）
- `templates/SOUL.sample.md` — 填好的虚构样例（看"填完长什么样"）
- `templates/config/` — 配置成品：config.yaml、Hindsight 配置与 bank 模板（复制-填空-启动）
- `skills/` — 起步技能包：4 个纪律 skill（记忆门控、能力首查、文档先行、蜂群派工），拷进 profile 即装
- `examples/` — **两个完整案例**：`zhibi/`（虚构实例，看跨领域怎么改）与 `real-cog/`（真实参考实例脱敏版，看原始出处长什么样）。每个都是三问→域枚举→卡型→示例卡→记忆引导词→决策留痕→任务契约→验收记录全链条贯通
- `scripts/privacy_scan.py` — 隐私发布门禁（公开版，不含私人词表）
- `scripts/repo_check.py` — 仓库结构门禁：文档链接、图件预览、skill 头、JSON 解析
- `.github/workflows/checks.yml` — CI：每次 push / PR 自动跑上面两道门禁
- `diagram/` — 交互式图件家族，**五型齐配**：workflow（`cog-method` 方法论流程 · `cog-loop` 技术循环）、architecture（`cog-system` 系统架构总图 · `cog-hindsight`/`cog-obsidian`/`cog-capability`/`cog-governance`/`cog-runtime` 五张组件详情）、sequence（`cog-sequence` 一次任务的时序）、dataflow（`cog-dataflow` 数据流）、lifecycle（`cog-lifecycle` 认知生命周期）。`cog-system`、`cog-loop` 的节点可点开组件详情。静态预览图在 `diagram/preview/`，已直接嵌入下一节
- `diagram/preview/` — 十一张图件的静态截图（PNG），供 README 直接展示

## 图件预览

图件由 [Archify](https://archify.si/zh) 生成（感谢开源）。交互式 HTML 在 `diagram/`，浏览器打开可切换主题/导出/点节点下钻；下方为对应静态截图。HTML 内嵌字体与图标，单页约 0.9MB；只想看图看下面的截图即可。

### 方法论总流程（workflow）

![方法论总流程：抽象思想怎么流起来](diagram/preview/cog-method.png)

### 系统架构总图（architecture）

![系统架构总图：认知系统](diagram/preview/cog-system.png)

### 一次任务的时序（sequence）

![一次任务的时序：从消息到沉淀](diagram/preview/cog-sequence.png)

### 数据流（dataflow）

![认知伙伴数据流](diagram/preview/cog-dataflow.png)

### 认知生命周期（lifecycle）

![认知生命周期：从经历到演化轨迹](diagram/preview/cog-lifecycle.png)

<details>
<summary>展开：技术循环总览 + 五张组件详情（6 张预览）</summary>

### 技术循环总览（workflow）

![认知伙伴每回合循环总览](diagram/preview/cog-loop.png)

### 记忆层详情（architecture）

![Hindsight 过程记忆详情](diagram/preview/cog-hindsight.png)

### 知识层详情（architecture）

![Obsidian 结论知识详情](diagram/preview/cog-obsidian.png)

### 能力层详情（architecture）

![能力层 skill / tool / MCP 详情](diagram/preview/cog-capability.png)

### 治理层详情（architecture）

![文档治理分层与流程详情](diagram/preview/cog-governance.png)

### 运行时详情（architecture）

![双运行时与蜂群详情](diagram/preview/cog-runtime.png)

</details>

## 现役插槽实现（可换，不锁死）

本方案建立在四个插槽上。以下是各插槽的现役实现——它们是**参考选型，不是依赖**：

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — 执行层插槽（会话、工具调度、技能系统、子代理派工）
- [Hindsight](https://github.com/hindsightai/hindsight) — 记忆层插槽（过程记忆后端：写入/检索/综合三接口）
- [Obsidian](https://obsidian.md) — 知识层插槽（本质是知识渲染器：读 markdown 与双链，出关系图）
- 搜索与抓取后端（如 firecrawl · ddgs · web-search MCP）— 感知层插槽（外部信息获取：搜索、抓取、阅读；产物不自动入库，先由主体判断价值）

换成别的组件，机制照转：知识库就是文件夹（换渲染器零损耗），记忆可全量导出。各插槽的契约与换件步骤见 `docs/00-core-ideas.md` §三。
本蓝图不重复这些工具的官方文档。它给出的是**把组件组织成一个认知系统**的方法。

## 常见问题（模拟 Q&A）

> 以下是"这个项目值不值得用"的常见疑问。答案保持诚实——包括对本项目不利的部分。

**Q：这个项目对别人有价值吗？谁该看？**

A：分众。对重度使用个人 agent、想搭长期认知体系的人：有真价值，且是稀缺货。对只想装个插件的普通用户：门槛过高。对 agent 工具开发者与研究者：可引用的设计词汇与参考架构。它是窄众刚需的方法论，不是大众产品。

**Q：Mem0、Zep、Letta 这些记忆框架已经有了，为什么还需要这个？**

A：它们解决"存哪"（向量库、时序图、记忆块），本项目解决"存什么、什么时候存、怎么不存垃圾"。把任何记忆后端接上、然后每轮自动写入，两周后召回里全是噪音。**纪律不能外包给基础设施。** 写入门控、稳定结论判定、认知演化轨迹这些是使用纪律，任何存储后端都需要它们。

**Q：有直接竞品吗？**

A：有近邻。例如 Personal-AI-Architecture（规格加蓝图形态）、若干 personal_agent 探索项目。本项目的差异：①从真实运行实践提炼，不是先验规格；②模板可照抄、案例全链条（虚构 + 脱敏实录双份）；③治理与隐私纪律内建（决策日志、发布门禁）。竞合而非独占——这个细分值得多种尝试。

**Q：我用 Claude Code 或其他 agent，不用 Hermes，能用吗？**

A：能。机制是本体，组件是插槽（`docs/00-core-ideas.md`）。四个插槽的契约与工具无关：知识层 = markdown + 双链 + 出图；记忆层 = 写入/检索/综合三接口加写入引导词；执行层 = skill + 工具 + 子代理；感知层 = 搜索抓取。把契约翻译到你的工具即可。映射指南见 `docs/09-portability.md`（四插槽对照、纪律逐条翻译、Claude Code 形状示例、硬约束边界）；其他框架按同形状翻译，欢迎 PR 补实测映射。

**Q：纪律靠模型自觉，有没有硬约束？**

A：诚实说：大部分纪律是文档与提示词，模型偶尔走神的风险存在。能机械化的部分本仓库尽量机械化：隐私扫描与结构检查进 CI（`.github/workflows/checks.yml`）；发布前的 `scripts/privacy_scan.py` 可以接进 pre-commit 或框架钩子；记忆后端支持写入前回调时，把四问做成服务端校验。硬约束的边界与做法见 `docs/09-portability.md` §四。

**Q：这套方法真的有效吗？有数据吗？**

A：目前没有外部有效性数据和第三方复刻。`docs/08-replication.md` 的十条是结构判据（系统有没有按架构转），不度量认知效果。要验效果，按 `docs/10-evaluation.md` 用探针集自测：召回命中率、噪声率、跨会话连续性、门控合规率。欢迎把自测数字开 issue 分享。

**Q：上手成本多高？**

A：半天搭出骨架。按 `AGENT.md` 走：读 30 分钟 → 问主人三问 → 按领域改 5 处 → 抄配置 → 十条验收。真正的成本在养成习惯：拍板留痕、改规则先提案、验收看证据——做三次成肌肉记忆。

**Q：为什么做成方法论仓库，而不是产品或插件？**

A：因为痛点的根子是使用方式，不是缺一个软件。插件能给你存储，给不了你"什么时候写、写什么"的判断。反过来，方法论配任何存储都能跑——这也是它刻意不锁死组件的原因。

**Q：这个需求真实吗？会不会没人需要？**

A：需求已被市场反复验证：agent 记忆品类的横向对比文铺天盖地，个人 agent 出现现象级项目（OpenClaw 上线约两个月 star 破 10 万）。但"想搭"和"愿意自建三层"之间有落差——本项目服务后者，受众窄但痛感强。

**Q：把认知系统开源出来，不怕泄露隐私吗？**

A：本仓库自己就是按"规范与实例分离"处理的：公开的只有方法与模板，真实实例脱敏后才进 `examples/real-cog/`，并配隐私扫描门禁（`scripts/privacy_scan.py`）与真值词表（本地存放）。这套做法本身就是仓库教的方法之一。

**Q：star 少是不是说明没价值？**

A：方法论仓库不自带传播。价值兑现靠精准分发：把单个机制写透（比如"写入门控"）、在"记忆全是噪音"的具体讨论里给链接、给其他 agent 写映射。star 是分发的结果，不是价值的判据。

## 项目状态与路线图

- **状态（2026-12）**：首版发布，单人维护。尚无外部复刻验证与效果数据——这是事实。在 issue 里写下你的使用反馈，比 star 更有用。
- **已完成**：框架映射初版（`docs/09-portability.md`）、效果自测协议（`docs/10-evaluation.md` + `templates/eval-probes.template.md`）、CI 双重门禁（`.github/workflows/checks.yml`）。
- **待做**：其他框架映射的实测补全（Claude Code 之外）、真实自测数据、上游版本适配（见 `docs/07-setup.md` 的「组件版本锚」）。
- **不做**：顶层架构大改（红线不变量与双运行时等核心结构保持稳定，见 `CONTRIBUTING.md`）。

## 许可

- `docs/`、`README.md`、`AGENT.md`、`CONTRIBUTING.md`、`examples/`、`diagram/`：[CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)
- `templates/`、`scripts/`、`skills/`：MIT（见 `LICENSE.md`）
- `diagram/` 内嵌第三方字体与图标的许可见各 HTML 内嵌的 notices 数据块（说明见 `LICENSE.md`）

欢迎贡献，规则见 `CONTRIBUTING.md`。

## 致谢

- 图件借助 [Archify](https://archify.si/zh) 生成，感谢开源。
- 感谢 [Hermes Agent](https://github.com/NousResearch/hermes-agent)、[Hindsight](https://github.com/hindsightai/hindsight)、[Obsidian](https://obsidian.md) 等开源与免费工具——它们作为现役插槽实现验证了这套方法。

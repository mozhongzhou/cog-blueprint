# 从零搭建指南

[English](../07-setup.md) | 中文

按七步把认知系统搭起来。每步给可复制的配置。
配置成品（不用手打）见 `templates/config/`：config.yaml 模板、hindsight 配置模板、bank 模板（含可直接抄的引导词）。装完用 `docs/08-replication.md` 验收。
路径占位符约定：

- `~/cog` = Hermes 的 profile 目录。即 `~/.hermes/profiles/<profile-name>/`。按你的 profile 名替换。
- `<vault-path>` = Obsidian vault 的路径。
- `<...>`、`/path/to/...` = 按本机情况替换。

搭好之后的目录总览：

```
~/cog/                          # profile 根（$HERMES_HOME）
├── SOUL.md                     # 身份宪法：使命、原则、红线
├── config.yaml                 # 主配置：模型、MCP、memory.provider
├── .env                        # API key。只放密钥，不进版本库
├── hindsight/
│   └── config.json             # 过程记忆的连接与参数
├── skills/                     # 技能目录
│   └── <category>/
│       └── <skill-name>/
│           ├── SKILL.md
│           └── references/
├── plugins/                    # 插件（含 hindsight 插件）
├── logs/                       # 运行日志
├── memories/                   # 画像记忆（可选）
└── docs/                       # 你的规则与治理文档（可选）
```

## 步骤 1：装 Hermes Agent，建 profile

1. 装 Hermes Agent。安装命令与文档链接见本仓库 README「现役插槽实现（可换，不锁死）」。装完跑 `hermes --version` 验证。
2. 建 profile。profile 是一套隔离的配置、技能、会话与记忆。认知系统整体住一个 profile。
   ```
   hermes profile create <profile-name>
   hermes profile use <profile-name>
   ```
   只建一个 profile。学习与工作两种节奏共用同一个认知主体。不拆两个 profile。
3. 选模型。`hermes model` 打开选择器。选你的模型与供应商。
   密钥放 `~/cog/.env`。config.yaml 只引环境变量名，不写密钥本体。
   自定义兼容端点的注册方式：
   ```
   hermes config set providers.<key>.name "<display-name>"
   hermes config set providers.<key>.base_url "<openai-compatible-base-url>"
   hermes config set providers.<key>.key_env "<ENV_VAR_NAME>"
   hermes config set providers.<key>.api_mode chat_completions
   ```
   再把密钥写进 `.env`：`<ENV_VAR_NAME>=<key>`。
   改配置一律用 `hermes config set`。不手改 config.yaml。缩进错了会弄坏配置文件。
4. 跑 `hermes doctor`。缺依赖它会报。
5. 写 `~/cog/SOUL.md`。它定义这个认知主体的使命、原则、红线。模板见本仓库 `templates/`。agent 每次会话都会读它。

## 步骤 2：装 Hindsight（过程记忆）

官方仓库：https://github.com/hindsightai/hindsight ｜ 文档：https://hindsight.ai/oss
（项目原属 Vectorize，更名 Hindsight AI 后仓库迁到 hindsightai 组织、镜像迁到 images.hindsight.ai。）

Hindsight 是记忆服务。一个容器同时提供两样：

- 记忆 API：默认 `http://localhost:8888`。读写记忆走这里。
- 网页控制台：默认 `http://localhost:9999`。管理界面。起不来不影响记忆功能。

### 2.1 部署容器

用 Docker 单容器部署。compose 文件示例：

```yaml
services:
  hindsight:
    image: images.hindsight.ai/hindsight:<version>
    restart: always
    ports:
      - "8888:8888"   # 记忆 API
      - "9999:9999"   # 网页控制台
    env_file:
      - hindsight.env
    volumes:
      - hindsight-data:<container-data-dir>
volumes:
  hindsight-data:
```

要点：

- 镜像必须显式指定版本标签。`latest` 标签可能停在旧版本。启动后 `GET /version` 核对实际版本。镜像组织名随项目更名可能变化，以官方发布页为准。
- 数据用 named volume。别把宿主磁盘 bind 挂给数据库。
- env 文件必须 LF 换行。CRLF 会让变量值混进控制字符，启动失败。
- 改了 env 后用 `docker compose up -d --force-recreate` 重建容器。普通 restart 可能不重读 env 文件。
- 升级流程：全量导出备份 → 拉新镜像 → 原参数重建（数据卷不动）→ 等 `/version` 就绪 → 验证四件（版本、条数、写一条探针、召回一次）。新容器自动跑库迁移。不要新建卷，不要手动搬数据。

LLM 相关环境变量（`hindsight.env`）：

```
HINDSIGHT_API_LLM_API_KEY=***
HINDSIGHT_API_LLM_BASE_URL=<your-llm-endpoint>
HINDSIGHT_API_LLM_MODEL=<your-llm>
HINDSIGHT_API_LLM_OUTPUT_LANGUAGE=Chinese
HINDSIGHT_API_LLM_REASONING_EFFORT=none
HINDSIGHT_API_LOG_LEVEL=info
```

- 提炼记忆是结构化抽取。关思考模式（`REASONING_EFFORT=none`）省 token。
- 输出语言统一。治中英混杂的记忆。
- 只放 `HINDSIGHT_API_LLM_*` 与日志级别。别灌 host、port 之类与容器内置默认冲突的变量。

验证：

```bash
curl http://localhost:8888/version    # 返回版本号
```

浏览器开 `http://localhost:9999` 看控制台（可选）。

### 2.2 建 bank

bank 是一个独立的记忆库。一个 profile 对应一个 bank。名字用 `<bank-name>`。
建法：控制台 9999 里创建，或 `POST /v1/default/banks`。

### 2.3 配 bank 引导词

写入质量靠引导词。改法：`PATCH /v1/default/banks/<bank-name>/config`。请求体包一层 `{"updates": {...}}`。裸字段会报错。
关键字段：

- `retain_mission`：写入提取的引导词。治噪第一闸。写清三件事：
  - 记什么。决定与拍板（保留时效与作用域）、偏好口径与自创命名、坑与教训（现象→根因→修法）、里程碑与状态、承诺与待办。
  - 不记什么。agent 的过程性输出（选项菜单、待选方案、确认请求、汇报模板）、知识正文、凭据、一次性寒暄。
  - 形式要求。每条自足，带对象、语境、时间锚。用户原话加引号保留。自创命名原样。
- `observations_mission`：长期观察的合成方向。只合成长期稳定的模式，不合成一次性事件。与旧观察冲突时显式标注取代关系。
- `reflect_mission`：reflect 的回答口径。区分事实与推断，标注所引记忆的时间，查不到就说查不到。
- `max_observations_per_scope`：每个作用域的观察上限。示例值 `300`。
- `default_timezone`：你的时区。示例 `Asia/Shanghai`。
- `retain_extraction_mode`：`concise`（默认）。`custom` 模式整段替换默认抽取管线，慎用。

心智模型（mental_models）与指令（directives）是独立实体，不是 config 字段。起步都可以空着：

- 心智模型不建零损失。每建一个，刷新走 LLM 循环，有成本。
- directives 是 reflect 专用硬规则。它不管写入过滤。写入过滤靠 `retain_mission` 加 agent 自查闸。

### 2.4 导出 bank 模板（配置保险）

bank 模板 = 一次导入就能重建全部配置的 JSON 清单。重装、换机靠它。
组装方式：拉当前配置与两个实体列表，拼成：

```json
{
  "version": "1",
  "bank": { "...": "GET /v1/default/banks/<bank-name>/config 返回的配置字段" },
  "mental_models": [],
  "directives": []
}
```

- `mental_models` 与 `directives` 从 API 拉现文。别硬编码空数组。库里有实体时写 `[]` 等于静默丢弃。
- 配置、心智模型、指令任何变更后立即重新导出。存档落后于库是常态。拿旧存档重导入会丢实体、带回旧值。
- 重导入前逐键对比模板与库现状。对不上先重新导出。
- 导入时 `version` 必须是字符串 `"1"`。写数字会被校验拒绝。
- 数据备份是另一件事。`transfer/export` 含心智模型与指令；`document-transfer` 只含文档与观察。迁移用前者，并单独对账两个实体。

## 步骤 3：配 Obsidian（知识库）

### 3.1 目录结构

```
<vault-path>/
├── 知识卡/
│   └── <主题>/                  # 顶层主题不编号
│       └── <N.章名>/
│           └── <N.M.卡名>.md
├── 附件/
└── 模板/
    └── 知识卡模板.md
```

- 命名用十进制层级：章 `N.名称`，卡 `N.M.名称.md`，更深一层 `N.M.K.名称`。无章节结构的主题内不编号。
- vault 范围铁则：vault 只装知识骨架（知识卡、模板、附件）。原始资料、权威库放 vault 外的独立目录。资料进 vault 会把关系图灌成噪音。搬东西进 vault 前先问：它是知识卡还是资料？资料放外面。

### 3.2 知识卡模板文件

`模板/知识卡模板.md`。frontmatter 加正文骨架：

```markdown
---
domain: <域值>
tags: [<tag1>, <tag2>]
source: <来源指针>
---
# <卡名>

## 正文
（锚题型：题 → 解 → 醒）
（工具卡型：触发 · 钩子 · 钥匙）
（速通型：总纲 → 级 N）

## 关联
- [[目标卡名]]（关系短语：为什么相关）
```

- `source` 标学习事件的指针。过程细节去 Hindsight 查。
- 三种卡型的结构与写入判据见 `docs/03-memory-model.md` §3、§4。

### 3.3 双链与图谱

- 双链写 `[[卡名]]`。目标是文件名去掉 `.md`。全库按名解析。
- 关联成对：A 链 B，B 必回链 A。关系短语写「为什么相关」，不写裸链。
- 验链：新增、改名、批量牵线后全库扫 `[[...]]`，逐个核对目标文件存在。Obsidian 外改名不会自动更新链接。
- 图谱：Ctrl+G 打开自带关系图。它是知识图谱的唯一正主。不另造静态图。
- Obsidian 设置：核心插件「模板」指向 `模板`。环境变量 `OBSIDIAN_VAULT_PATH` 写 vault 路径。agent 的 obsidian skill 靠它定位。

## 步骤 4：配 MCP

MCP 服务器给 agent 加外部能力。配置写在 `~/cog/config.yaml` 的 `mcp_servers` 段。
两种传输：stdio（本地命令）与 HTTP（远程服务）。

```yaml
mcp_servers:
  <server-name>:
    command: "<command>"          # npx / uvx / 可执行文件绝对路径
    args: ["-y", "<package-name>"]
    env:
      <ENV_KEY>: "<value>"        # 密钥只放这里
    timeout: 120                  # 单次工具调用超时（秒）
    connect_timeout: 60           # 启动连接超时（秒）

  <remote-server-name>:
    url: "https://<host>/mcp"
    headers:
      Authorization: "Bearer <token>"
    timeout: 180
```

也可以用 CLI 添加与测试：

```
hermes mcp add <name> --command <command> --args <args...>
hermes mcp test <name>
hermes mcp list
```

要点：

- 依赖：npx 服务器要 Node.js；uvx 服务器要 uv；Hermes 要装 MCP 支持。
- 工具命名：`mcp_<server-name>_<tool-name>`。连字符与点换成下划线。
- 安全：stdio 子进程只继承安全的基线环境变量。API key 之类被过滤。密钥必须显式写进 `env` 段。
- 增删服务器要重启 Hermes。断线自动重连，指数退避。
- Windows 上服务器向 stdout 写非 ASCII 字符报编码错时，给该服务器加 `env: { PYTHONUTF8: "1" }`。
- 排错：stdio 子进程的报错都在 `~/cog/logs/mcp-stderr.log`。

## 步骤 5：配 skill 目录

skill 是可复用的操作方法。按需加载：匹配到任务才载入正文。

目录组织：

```
~/cog/skills/
└── <category>/                  # 如 memory、productivity、research
    └── <skill-name>/
        ├── SKILL.md
        └── references/          # 可选：补充文档
            └── <topic>.md
```

SKILL.md 的 frontmatter：

```yaml
---
name: <skill-name>
description: "Use when <触发条件>. <行为描述>."
tags: [<tag1>, <tag2>]
---
```

- `description` 写「Use when …」句式：触发条件 + 行为。任务匹配靠它。写清「什么时候用我」，不写分类名。
- 最小可用字段是 `name` 与 `description`。可选字段：`version`、`related_skills`、`metadata`。
- 补充文档放 `references/`。SKILL.md 里按相对路径引用。
- skill 写「怎么做」，不写个人记忆。个人记忆归过程记忆与画像。
- 装现成 skill：`hermes skills install <owner>/<repo>/<skill-dir> -y`。装完验证文件真的落在 `skills/` 下。目录里带分类子目录，浅层列表看不到不算安装失败。

## 步骤 6：把记忆层接回 agent

三件事对齐：插件、provider、连接配置。

1. 启用 Hindsight 插件（`~/cog/plugins/hindsight/`；`hermes plugins` 里启用）。
2. 在 `~/cog/config.yaml` 设 `memory.provider: hindsight`。命令：`hermes config set memory.provider hindsight`。
3. 写 `~/cog/hindsight/config.json`。也可以先跑 `hermes memory setup` 走向导生成骨架，再按下表补全调参键。

```json
{
  "mode": "local_external",
  "api_url": "http://localhost:8888",
  "bank_id": "<bank-name>",
  "budget": "high",
  "memory_mode": "hybrid",
  "auto_retain": false,
  "auto_recall": true,
  "recall_types": "observation",
  "recall_max_tokens": 4096,
  "observation_scopes": "shared",
  "timeout": 120
}
```

字段说明：

- `mode: local_external`：连本地自部署的 Hindsight。
- `api_url`：记忆 API 地址。默认 `http://localhost:8888`。
- `bank_id`：步骤 2 建的 bank 名。与实际 bank 名一字不差。
- `auto_retain: false`：写入门控的核心。关掉每轮自动写。插件默认值是 `true`，必须手动关。机制见 `docs/03-memory-model.md` §5。
- `auto_recall: true`：每回合自动预取相关记忆。
- `recall_types: observation`：预取观察层。
- `observation_scopes: shared`：观察跨会话聚合。防「一个会话一条观察」。
- `budget: high` 与 `recall_max_tokens: 4096`：检索预算。低频写入配高预算。
- `timeout`：单次记忆请求超时（秒）。

要点：

- 配置解析顺序：profile 的 `hindsight/config.json` → 全局 `~/.hindsight/config.json` → 环境变量。config.json 一旦存在就全权接管。别双写。
- 调参键（`auto_retain`、`auto_recall`、`recall_types`、`retain_every_n_turns` 等）只住 config.json。环境变量只兜底连接参数（`HINDSIGHT_MODE`、`HINDSIGHT_API_URL`、`HINDSIGHT_BANK_ID`、`HINDSIGHT_BUDGET`、`HINDSIGHT_TIMEOUT`）。
- 生效时机：provider 在会话初始化时解析一次。改完配置开新会话才生效。旧会话还按开场时的配置跑。
- 假象一：`hermes memory status` 报缺 API key。多数是 config.json 不在，mode 落回云端模式在要 key。不是真缺 key。
- 假象二：系统提示「记忆已启用」。这只说明 provider 配好了，不保证服务在跑。动手前探活：`GET /version` 或调一次 recall。
- 会话里记忆工具不可用不等于服务挂了。HTTP API 仍可直连 8888 读写。

验证一条命令：

```bash
HERMES_HOME=~/cog hermes memory status
# 期望输出：Status: available
```

## 步骤 7：首日检查清单

逐项打勾：

- [ ] `hermes --version` 正常。`hermes doctor` 无缺项。
- [ ] profile 建好。`hermes profile list` 能看到 `<profile-name>`。
- [ ] 模型应答正常。一次问答走通。
- [ ] `GET http://localhost:8888/version` 返回版本号。
- [ ] 控制台 `http://localhost:9999` 能打开（可选项）。
- [ ] bank `<bank-name>` 已建。名字与 `hindsight/config.json` 的 `bank_id` 一致。
- [ ] bank 引导词就位。`retain_mission` 写清记什么、不记什么。
- [ ] `hindsight/config.json` 就位。`auto_retain` 是 `false`。
- [ ] `hermes memory status` 报 available。
- [ ] 显式 retain 一条探针记忆。recall 能召回它。
- [ ] Obsidian 目录结构就位。模板插件指向 `模板`。
- [ ] 双链 `[[卡名]]` 点击可跳转。Ctrl+G 关系图能看到节点。
- [ ] MCP 工具出现在工具列表。命名形如 `mcp_<server>_<tool>`。
- [ ] skill 能被加载。触发条件命中时正文进上下文。
- [ ] bank 模板已导出存档。`config.yaml` 与 `hindsight/config.json` 备份到你自己的配置仓。
- [ ] 准备公开分享配置时：跑隐私扫描，确认无真实路径、账号、密钥。

## 接下来

- `docs/03-memory-model.md`：写入纪律与判别规则。配好之后按它用。
- `docs/04-capability.md`：能力层治理。
- `docs/06-governance.md`：规则怎么改、决策怎么留痕。

## 组件版本锚（写作时实测）

配置键与接口会随上游升级变化。本手册的操作细节锚定到写作时的版本（2026-12）；升级后以各项目官方文档为准，发现文档漂移欢迎提 issue。

- Hermes Agent：v1.0.0（2026.9.24）
- Hindsight：API v1.3.2（镜像 `images.hindsight.ai/hindsight`）
- Obsidian：现行版本即可（只用 markdown、双链、自带关系图与模板插件）

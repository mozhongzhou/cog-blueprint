# Setup from Scratch

English | [中文](zh/07-setup.md)

Stand the cognitive system up in seven steps. Each step gives copyable configuration.
For the finished configuration files (no hand typing) see `templates/config/`: config.yaml template, hindsight config template, bank template (with guidance prompts you can copy directly). After setup, run acceptance with `docs/08-replication.md`.
Path placeholder conventions:

- `~/cog` = the Hermes profile directory. That is, `~/.hermes/profiles/<profile-name>/`. Replace it with your profile name.
- `<vault-path>` = the path of the Obsidian vault.
- `<...>`, `/path/to/...` = replace to match your own machine.

Directory overview once set up:

```
~/cog/                          # profile root ($HERMES_HOME)
├── SOUL.md                     # identity constitution: mission, principles, red lines
├── config.yaml                 # main config: model, MCP, memory.provider
├── .env                        # API keys. Secrets only, never committed
├── hindsight/
│   └── config.json             # process memory connection and parameters
├── skills/                     # skills directory
│   └── <category>/
│       └── <skill-name>/
│           ├── SKILL.md
│           └── references/
├── plugins/                    # plugins (including the hindsight plugin)
├── logs/                       # runtime logs
├── memories/                   # profile memory (optional)
└── docs/                       # your rules and governance docs (optional)
```

## Step 1: Install Hermes Agent, create a profile

1. Install Hermes Agent. Install commands and doc links are in this repo's README, "Current Slot Implementation (replaceable, not locked in)". After installing, run `hermes --version` to verify.
2. Create a profile. A profile is one isolated set of configuration, skills, sessions, and memory. The cognitive system lives in a single profile as a whole.
   ```
   hermes profile create <profile-name>
   hermes profile use <profile-name>
   ```
   Create only one profile. The learning rhythm and the work rhythm share one cognitive subject. Do not split them into two profiles.
3. Choose a model. `hermes model` opens the selector. Pick your model and provider.
   Keys go in `~/cog/.env`. config.yaml references only environment variable names and never holds the key itself.
   How to register a custom compatible endpoint:
   ```
   hermes config set providers.<key>.name "<display-name>"
   hermes config set providers.<key>.base_url "<openai-compatible-base-url>"
   hermes config set providers.<key>.key_env "<ENV_VAR_NAME>"
   hermes config set providers.<key>.api_mode chat_completions
   ```
   Then write the key into `.env`: `<ENV_VAR_NAME>=<key>`.
   Always change configuration with `hermes config set`. Do not hand-edit config.yaml. One wrong indent breaks the config file.
4. Run `hermes doctor`. It reports missing dependencies.
5. Write `~/cog/SOUL.md`. It defines this cognitive subject's mission, principles, and red lines. Templates are in this repo's `templates/`. The agent reads it every session.

## Step 2: Install Hindsight (process memory)

Official repo: https://github.com/hindsightai/hindsight ｜ Docs: https://hindsight.ai/oss
(The project originally belonged to Vectorize; after the rename to Hindsight AI the repo moved to the hindsightai org and the images moved to images.hindsight.ai.)

Hindsight is the memory service. One container provides two things at once:

- Memory API: default `http://localhost:8888`. Reads and writes of memory go through here.
- Web console: default `http://localhost:9999`. The management UI. If it fails to start, memory still works.

### 2.1 Deploy the container

Deploy a single Docker container. Example compose file:

```yaml
services:
  hindsight:
    image: images.hindsight.ai/hindsight:<version>
    restart: always
    ports:
      - "8888:8888"   # memory API
      - "9999:9999"   # web console
    env_file:
      - hindsight.env
    volumes:
      - hindsight-data:<container-data-dir>
volumes:
  hindsight-data:
```

Key points:

- The image must pin an explicit version tag. The `latest` tag may sit on an old version. After startup, check the actual version with `GET /version`. The image org name may change as the project renames; the official release page is authoritative.
- Use a named volume for data. Do not bind-mount a host disk for the database.
- The env file must use LF line endings. CRLF mixes control characters into variable values and startup fails.
- After changing env, rebuild the container with `docker compose up -d --force-recreate`. A plain restart may not reread the env file.
- Upgrade process: full export backup → pull the new image → recreate with the same parameters (data volume untouched) → wait for `/version` to be ready → verify four things (version, counts, write one probe, recall once). The new container runs the database migration automatically. Do not create a new volume, and do not move data by hand.

LLM-related environment variables (`hindsight.env`):

```
HINDSIGHT_API_LLM_API_KEY=***
HINDSIGHT_API_LLM_BASE_URL=<your-llm-endpoint>
HINDSIGHT_API_LLM_MODEL=<your-llm>
HINDSIGHT_API_LLM_OUTPUT_LANGUAGE=Chinese
HINDSIGHT_API_LLM_REASONING_EFFORT=none
HINDSIGHT_API_LOG_LEVEL=info
```

- Memory extraction is structured extraction. Turn off thinking mode (`REASONING_EFFORT=none`) to save tokens.
- Unify the output language. This cures memories mixed between Chinese and English.
- Include only `HINDSIGHT_API_LLM_*` and the log level. Do not pour in host, port, and similar variables that collide with the container's built-in defaults.

Verify:

```bash
curl http://localhost:8888/version    # returns the version number
```

Open `http://localhost:9999` in a browser to see the console (optional).

### 2.2 Create the bank

A bank is an independent memory store. One profile maps to one bank. Use `<bank-name>` for the name.
How to create: create it in the console on 9999, or `POST /v1/default/banks`.

### 2.3 Configure the bank guidance prompts

Write quality rests on the guidance prompts. How to change them: `PATCH /v1/default/banks/<bank-name>/config`. Wrap the request body in `{"updates": {...}}`. Bare fields return an error.
Key fields:

- `retain_mission`: the guidance prompt for write extraction. The first gate against noise. State three things clearly:
  - What to record. Decisions and calls (keep validity window and scope), preference wording and self-coined names, pitfalls and lessons (symptom → root cause → fix), milestones and status, commitments and todos.
  - What not to record. The agent's process output (option menus, candidate plans, confirmation requests, report templates), knowledge body text, credentials, one-off pleasantries.
  - Form requirements. Each entry self-contained, carrying object, context, and time anchor. Keep the user's original words in quotes. Keep self-coined names as they are.
- `observations_mission`: the synthesis direction for long-term observations. Synthesize only long-term stable patterns, never one-off events. On conflict with an old observation, mark the replacement relation explicitly.
- `reflect_mission`: the answer stance for reflect. Separate fact from inference, stamp the time of each memory it cites, and say not-found when nothing is found.
- `max_observations_per_scope`: the observation cap per scope. Example value `300`.
- `default_timezone`: your timezone. Example `Asia/Shanghai`.
- `retain_extraction_mode`: `concise` (default). `custom` mode replaces the whole default extraction pipeline in one go; use with care.

Mental models (mental_models) and directives (directives) are independent entities, not config fields. Both can stay empty to start:

- Creating no mental models loses nothing. Each one you create refreshes through an LLM loop and costs money.
- directives are hard rules for reflect only. They do not govern write filtering. Write filtering rests on `retain_mission` plus the agent's self-check gate.

### 2.4 Export the bank template (configuration insurance)

The bank template = a JSON manifest that rebuilds the whole configuration with one import. Reinstalls and machine changes rely on it.
How to assemble: pull the current configuration and the two entity lists, then build:

```json
{
  "version": "1",
  "bank": { "...": "config fields returned by GET /v1/default/banks/<bank-name>/config" },
  "mental_models": [],
  "directives": []
}
```

- Pull `mental_models` and `directives` live from the API. Do not hardcode empty arrays. Writing `[]` while the store holds entities silently drops them.
- Re-export immediately after any change to configuration, mental models, or directives. An archive behind the store is the normal state. Re-importing an old archive loses entities and brings old values back.
- Before re-importing, compare the template against the store's current state key by key. If they disagree, re-export first.
- On import, `version` must be the string `"1"`. A number gets rejected by validation.
- Data backup is a separate matter. `transfer/export` includes mental models and directives; `document-transfer` includes only documents and observations. Use the former for migration, and reconcile the two entities separately.

## Step 3: Configure Obsidian (knowledge base)

### 3.1 Directory structure

```
<vault-path>/
├── 知识卡/
│   └── <topic>/                  # top-level topics carry no number
│       └── <N.chapter-name>/
│           └── <N.M.card-name>.md
├── 附件/
└── 模板/
    └── 知识卡模板.md
```

- Naming uses decimal hierarchy: chapter `N.name`, card `N.M.name.md`, one level deeper `N.M.K.name`. Topics without a chapter structure carry no numbers.
- Vault scope iron rule: the vault holds only the knowledge skeleton (knowledge cards, templates, attachments). Raw materials and authoritative libraries go in separate directories outside the vault. Materials inside the vault flood the graph with noise. Before moving anything into the vault, ask: is it a knowledge card or a material? Materials go outside.

### 3.2 Knowledge card template file

`模板/知识卡模板.md`. Frontmatter plus body skeleton:

```markdown
---
domain: <domain-value>
tags: [<tag1>, <tag2>]
source: <source-pointer>
---
# <card-name>

## Body
(anchor-problem type: problem → solution → realization)
(tool-card type: trigger · hook · key)
(quick-pass type: overview → level N)

## Related
- [[target-card-name]] (relation phrase: why it is related)
```

- `source` marks the pointer to the learning event. For process details, go look in Hindsight.
- For the structure and write criteria of the three card types, see `docs/03-memory-model.md` §3, §4.

### 3.3 Backlinks and graph

- Backlinks are written `[[card-name]]`. The target is the file name minus `.md`. The whole vault resolves by name.
- Relations come in pairs: A links to B, B must link back to A. The relation phrase says "why it is related", not a bare link.
- Link check: after additions, renames, or batch linking, scan the whole vault for `[[...]]` and check each target file exists one by one. Renames done outside Obsidian do not update links automatically.
- Graph: Ctrl+G opens the built-in graph view. It is the single rightful owner of the knowledge graph. Do not build a separate static graph.
- Obsidian settings: the core plugin "Templates" points to `模板`. Set the environment variable `OBSIDIAN_VAULT_PATH` to the vault path. The agent's obsidian skill relies on it to locate the vault.

## Step 4: Configure MCP

MCP servers add external capabilities to the agent. Configuration goes in the `mcp_servers` section of `~/cog/config.yaml`.
Two transports: stdio (local command) and HTTP (remote service).

```yaml
mcp_servers:
  <server-name>:
    command: "<command>"          # npx / uvx / absolute path of an executable
    args: ["-y", "<package-name>"]
    env:
      <ENV_KEY>: "<value>"        # secrets go here only
    timeout: 120                  # per-call tool timeout (seconds)
    connect_timeout: 60           # startup connect timeout (seconds)

  <remote-server-name>:
    url: "https://<host>/mcp"
    headers:
      Authorization: "Bearer <token>"
    timeout: 180
```

You can also add and test with the CLI:

```
hermes mcp add <name> --command <command> --args <args...>
hermes mcp test <name>
hermes mcp list
```

Key points:

- Dependencies: npx servers need Node.js; uvx servers need uv; Hermes needs MCP support installed.
- Tool naming: `mcp_<server-name>_<tool-name>`. Hyphens and dots become underscores.
- Security: stdio subprocesses inherit only the safe baseline of environment variables. API keys and the like are filtered out. Secrets must be written explicitly into the `env` section.
- Adding or removing a server requires restarting Hermes. Dropped connections reconnect automatically with exponential backoff.
- On Windows, when a server errors on encoding by writing non-ASCII to stdout, add `env: { PYTHONUTF8: "1" }` to that server.
- Troubleshooting: stdio subprocess errors all land in `~/cog/logs/mcp-stderr.log`.

## Step 5: Configure the skill directory

A skill is a reusable operating method. Loaded on demand: the body loads only when a task matches.

Directory layout:

```
~/cog/skills/
└── <category>/                  # e.g. memory, productivity, research
    └── <skill-name>/
        ├── SKILL.md
        └── references/          # optional: supporting docs
            └── <topic>.md
```

SKILL.md frontmatter:

```yaml
---
name: <skill-name>
description: "Use when <trigger>. <behavior>."
tags: [<tag1>, <tag2>]
---
```

- Write `description` in the "Use when …" form: trigger condition + behavior. Task matching rides on it. Say clearly "when to use me"; do not write a category name.
- The minimum usable fields are `name` and `description`. Optional fields: `version`, `related_skills`, `metadata`.
- Supporting docs go in `references/`. Reference them by relative path inside SKILL.md.
- A skill says "how to do it", not personal memory. Personal memory belongs to process memory and the profile.
- Install an existing skill: `hermes skills install <owner>/<repo>/<skill-dir> -y`. After installing, verify the files really landed under `skills/`. A category subdirectory inside means a shallow listing will not show them; that does not count as an install failure.

## Step 6: Wire the memory layer back into the agent

Three things in alignment: plugin, provider, connection config.

1. Enable the Hindsight plugin (`~/cog/plugins/hindsight/`; enable it in `hermes plugins`).
2. Set `memory.provider: hindsight` in `~/cog/config.yaml`. Command: `hermes config set memory.provider hindsight`.
3. Write `~/cog/hindsight/config.json`. Or run `hermes memory setup` first to walk the wizard into a skeleton, then fill in the tuning keys from the table below.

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

Field notes:

- `mode: local_external`: connect to a locally self-deployed Hindsight.
- `api_url`: the memory API address. Default `http://localhost:8888`.
- `bank_id`: the bank name created in step 2. Identical, character for character, to the actual bank name.
- `auto_retain: false`: the core of the write gate. Turns off per-turn automatic writing. The plugin default is `true`, so it must be turned off by hand. For the mechanism see `docs/03-memory-model.md` §5.
- `auto_recall: true`: prefetch relevant memories automatically every turn.
- `recall_types: observation`: prefetch the observation layer.
- `observation_scopes: shared`: observations aggregate across sessions. Prevents "one observation per session".
- `budget: high` with `recall_max_tokens: 4096`: retrieval budget. Low-frequency writes pair with a high budget.
- `timeout`: per-request memory timeout (seconds).

Key points:

- Config resolution order: the profile's `hindsight/config.json` → the global `~/.hindsight/config.json` → environment variables. Once config.json exists it takes over completely. Do not write both.
- Tuning keys (`auto_retain`, `auto_recall`, `recall_types`, `retain_every_n_turns`, etc.) live only in config.json. Environment variables only cover connection parameters as a fallback (`HINDSIGHT_MODE`, `HINDSIGHT_API_URL`, `HINDSIGHT_BANK_ID`, `HINDSIGHT_BUDGET`, `HINDSIGHT_TIMEOUT`).
- When it takes effect: the provider resolves once at session initialization. After changing the config, open a new session for it to apply. Old sessions still run on the config from when they started.
- False alarm one: `hermes memory status` reports a missing API key. Most often config.json is absent, so mode falls back to cloud mode and asks for a key. The key is not really missing.
- False alarm two: the system prompt says "memory enabled". That only means the provider is configured; it does not guarantee the service is running. Liveness-check before acting: `GET /version` or call recall once.
- Memory tools being unavailable in a session does not mean the service is down. The HTTP API can still be reached directly on 8888 for reads and writes.

One command to verify:

```bash
HERMES_HOME=~/cog hermes memory status
# expected output: Status: available
```

## Step 7: Day-one checklist

Tick item by item:

- [ ] `hermes --version` works. `hermes doctor` shows nothing missing.
- [ ] profile created. `hermes profile list` shows `<profile-name>`.
- [ ] The model answers normally. One question-and-answer round goes through.
- [ ] `GET http://localhost:8888/version` returns a version number.
- [ ] The console `http://localhost:9999` opens (optional item).
- [ ] bank `<bank-name>` created. The name matches `bank_id` in `hindsight/config.json`.
- [ ] bank guidance prompts in place. `retain_mission` states clearly what to record and what not to.
- [ ] `hindsight/config.json` in place. `auto_retain` is `false`.
- [ ] `hermes memory status` reports available.
- [ ] Explicitly retain one probe memory. recall can retrieve it.
- [ ] Obsidian directory structure in place. The Templates plugin points to `模板`.
- [ ] Clicking the backlink `[[card-name]]` jumps to the target. Ctrl+G graph shows nodes.
- [ ] MCP tools appear in the tool list. Names look like `mcp_<server>_<tool>`.
- [ ] A skill can be loaded. When the trigger condition hits, the body enters context.
- [ ] bank template exported to archive. `config.yaml` and `hindsight/config.json` backed up to your own config repo.
- [ ] When preparing to share the config publicly: run a privacy scan and confirm no real paths, accounts, or keys.

## Next

- `docs/03-memory-model.md`: write discipline and discrimination rules. Use it once setup is done.
- `docs/04-capability.md`: capability layer governance.
- `docs/06-governance.md`: how rules change, how decisions leave a trail.

## Component version anchors (measured at writing time)

Config keys and interfaces change as upstream upgrades. The operational details in this manual are anchored to the versions at writing time (2026-12); after an upgrade, each project's official docs are authoritative. Issues about doc drift are welcome.

- Hermes Agent: v1.0.0 (2026.9.24)
- Hindsight: API v1.3.2 (image `images.hindsight.ai/hindsight`)
- Obsidian: any current version (only markdown, backlinks, the built-in graph view, and the Templates plugin are used)

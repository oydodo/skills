# Changelog

本文件是 `oydodo/skills` 的**版本记录**，供 Claude、Codex、ChatGPT 及后来接手的 Agent 阅读。它说明每一版**改变了什么、为什么改变**；现行的规矩见根目录 [AGENTS.md](AGENTS.md) 和各目录的 README。它不是每次会话都必须加载的系统提示词。

- **唯一维护源**：仓库根目录 `CHANGELOG.md`；发布时复制到 Plugin 根目录，供安装后的 Claude Code、Codex 等按需查阅。
- **版本对应**：以 [GitHub Releases](https://github.com/oydodo/skills/releases) 和已合并 PR 为准；`v0.1.9` 引入版本记录分发；此后每版按本文件记录变更。
- **不要混淆**：代码合并、CI 通过、ZIP 发布、Marketplace 已同步、Agent 实际触发，是不同的验收层级。

## [0.1.52] - 2026-12-30

### Added & Changed — 引入 3 项 MIT 改编自维护 Skill（`design-principles`、`project-goals`、`empirical-research`），接通 `core/soul.md` → `crux-first-reasoning` 三子路由，并移除 `12`/`4,000` 人造硬帽

- 情景：为补齐复杂判断与高代价变更中长期存在的三个具体操作缺口——验收标准暗中偏离用户原意或缺不回退护栏、同类取舍反复重演却缺少项目级裁决依据、以及面对未经实证的“更快/更好/该加 X”主张缺少最便宜证伪与单字裁决闭环——本版引入改编自 `frankchu91/elemental-agent-skills`（MIT）的三项自维护 Skill，并在 [`core/soul.md`](core/soul.md) 与 [`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md) 接通轻量路由入口，同时移除 `registry/skills.yaml` 中拍脑袋的 `12`/`4,000` 人造硬帽、改为输出客观统计并保留两项结构门禁。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精、自维护与外部分离”“独立触发、按需联动，不做强制流水线（任务复杂时抓住关键、任务明确时直接完成）”与“一个来源，多端分发”方向，**零改动 `core/hooks.json` 与 `registry/external.yaml`**。
- **最小补入 [`core/soul.md`](core/soul.md) 入口（仅改 L3，其余 L1、L5–L24 逐字不动）**：在 L3 补入“非机械或需判断的问题先 `use /crux-first-reasoning`（按宿主机制或读其 `SKILL.md` 执行）；简单事实、翻译或机械任务直接做，不套额外流程”，绝不复制任何 Crux 或子 Skill 正文进入常驻 Soul。
- **更新 [`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md) 与 [`references/evaluation.md`](skills/crux-first-reasoning/references/evaluation.md)**：完整保留原有 Core Actions 1–3 主干、4 Scenario Crash Tests、Clean-Context Split-Brain Check（含 L29 原有 `(does not replace \`evolve-agent-rules\` F3 red-team)` 括号）与 `references/` 指针；在 Step 1/2/3 原位挂入 `use /project-goals`（验收标准被定义、修改或不清楚时触发）、`use /design-principles`、`use /empirical-research` 三个明确时机路由，末尾补 1 句实调与诚实边界（须经宿主机制或直读其 `SKILL.md` 实际执行并落出具体证据，不得仅口头点名或将散文路由当作确定性硬保证），并增补 Cases 32–35 三子路由正向/负控评估用例。
- **新增 3 项正式自维护 Skill（全部 `source: maintained`、`invocation: auto`，各含 `SKILL.md`、严格 `allow_implicit_invocation: true` 的 `agents/openai.yaml`、`references/evaluation.md` 与上游 MIT `LICENSE`）**：
  - [`skills/design-principles/`](skills/design-principles/SKILL.md)（`domain: cognition`）：保留上游二选一裁决规则、证据提炼+人工拍板（`5–9` 条仅作经验参考而非硬门禁）、每次 1–3 条并说明改变的选择、冲突升级、修订防堆积与反模式骨架；本地化坚持基础设施优先（先读 `SOUL`/`Schema`/`PRODUCT.md`/`AGENTS.md`/`README.md`/`PLAN.md`/架构文档/`Git 历史`/Item，不盲建平行 `PRINCIPLES.md`），去掉 `scripts/elemental.py`，有 `P<n>` 引 ID、无则引真实 `file:line`/commit SHA（严禁造假编号），并与 `core/soul.md` 与 `engineering-principles` 明确分工。
  - [`skills/project-goals/`](skills/project-goals/SKILL.md)（`domain: cognition`）：保留上游用户结果导向、先立判据后验真与显式退场骨架（`3–5` 项仅作经验参考而非硬门禁）；本地化采用**定性/定量双轨**——凡验收标准被定义、修改或不清楚即触发（不依赖先自觉察觉偏差），所有适用任务必选“用户原意 vs 当前/改后验收并排对照（尽可能逐字引用原话并附出处，转述须显式标 `[paraphrase]`；若实质缩小、替换或删除原意必须先恢复对齐或经有权决策者确认，绝不按子项调整直接施工）+ 从已知原意/真实规则/现有行为提取不回退护栏（未建立则如实注明，不为填表现编，新建议须明标为建议）+ 可核验方法”，仅对真实可量化对象强制要求实测基线+目标+精确复现命令（严禁对定性任务造假 KPI）；基础设施优先（先查原始用户意图出处、`SOUL`/全局规则、`Git 历史`、实际现状/变更以及 `PRODUCT.md`/`PLAN.md`/`README.md`/`Schema`/`AGENTS.md`/相关 Item/既有测试与基准脚本，不盲建平行 `GOALS.md`），去掉 `scripts/elemental.py` 与僵硬 `G<n>` 失败判定。
  - [`skills/empirical-research/`](skills/empirical-research/SKILL.md)（`domain: investigation`）：保留上游 7 步闭环（可证伪命题 → 原则/目标 desk-check → 预登记阈值 → 6 级最便宜证伪梯级 → 复现方法、观察/解释分离与护栏同报 → 单字裁决 `Adopt`/`Adapt`/`Reject`/`Ask` → 落盘防复燃）；本地化直读项目既有原则与目标真源（不因缺 `PRINCIPLES.md`/`GOALS.md` 文件名拒绝裁决），优先写回该事项既有 Item、活跃 Note 或归属项目文件（仅无现有归属载体时才按仓内惯例在 `docs/research/` 或 `docs/notes/` 新建单篇记录），去掉 `scripts/elemental.py`，并与 `research`（外部一手双面调研）、`scout`（模糊多轮探路）及外部 `prototype` 明确互排。
- **最小对齐相邻 Skill 边界**：[`skills/research/SKILL.md`](skills/research/SKILL.md) 明确排除面向本项目原则/验收的假设证伪与单字裁决（交 `empirical-research`）；[`skills/engineering-principles/SKILL.md`](skills/engineering-principles/SKILL.md) 在 `Guardrail` 明确其管跨仓通用软件工程手艺、具体项目二选一取舍宪法交 `design-principles`；[`skills/skill-composer/SKILL.md`](skills/skill-composer/SKILL.md) 同步更新 18 项正交套件地图（`13 auto + 5 manual`）并清理旧 `auto_budget` 硬帽措辞。
- **移除 `12`/`4,000` 人造硬帽，保留真实统计与两项结构门禁**：[`registry/skills.yaml`](registry/skills.yaml) 升至 `version: 33` 并移除 `auto_budget`；[`scripts/build_plugins.py`](scripts/build_plugins.py) 移除 `validate_auto_budget()` 硬报错门槛，改为 `auto_description_stats()` 输出真实客观统计，完整保留 `validate_invocation_policy()` 与 `validate_external_boundaries()` 两项结构门禁；同步更新 `tests/` 与全仓说明文档（零散文行数/字数代理测试）。
- **构建与实测统计**：通过 `scripts/build_plugins.py --write` 同步生成 `.agents/` 与 `plugins/oydodo-skills/`（`v0.1.51 → v0.1.52`）；当前主包共 **`18` 项自维护 Skill**（**`13 auto / 5 manual`**），`13` 项 `auto` 折叠后 `description` 总字符实测 **`4,794c`**。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像与两项结构门禁一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试、三端 ZIP 打包核验与公仓隐私词零命中扫描；**各客户端实际触发、冷启动遵循、合入 `main`、GitHub Release 发版及四端本机缓存同步均未执行/未验证（`unverified`）**。

## [0.1.51] - 2026-12-29

### Changed — 原位深化 `core/soul.md` 第 4 条「知反」辩证法世界观并保留原高信号核查锚点

- 情景：为补强常驻底色中「知反」的辩证法世界观——阐明事物随条件与关联因素变化可能走向反面、孤立追求单一目标反使目标落空并产生消极后果，同时完整保留原有“收益与代价、局部与整体、二阶效应及真实目标与代理指标、确认消解问题而非转移问题”高信号决策核查锚点，仅对 [`core/soul.md`](core/soul.md) 第 10 行做精确原位修订。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”“判断更可靠”与“一个来源，多端分发”方向，**除 `core/soul.md` 第 10 行外逐字节保持不变，零改动 `core/hooks.json`、`registry/skills.yaml`、`registry/external.yaml` 及 `skills/`**。
- **原位更新 [`core/soul.md`](core/soul.md)**（仅第 10 行）：将第 4 条「知反」来源标注扩为 `（《道德经》《矛盾论》）`，前补辩证法转化与孤立目标反噬判断，并与原有反面核查锚点自然衔接。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 同步生成 `.agents/SOUL.md`、`plugins/oydodo-skills/core/soul.md`、`CHANGELOG.md` 镜像及插件清单版本号（`v0.1.50 → v0.1.51`）；15 项自维护 Skill 与 `auto_budget`（`10/12 auto`、`3,304/4,000c`）保持不变。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像与硬门禁一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试（`43/43`）及 3 份 Soul 文件 SHA-256 逐字节一致性核验；**本地四端缓存同步、Dot/Duet 同步、远端发版及新会话实效均未执行/未验证（`unverified`）**。

## [0.1.50] - 2026-12-25

### Changed — 为 `subagent-delegation` 补齐批量联网搜索/外部抓取委派与离线只读沙箱改派规则，并最小对齐 `research` 委派边界

- 情景：针对日常协作中高频出现的两类子代理委派盲区做极简精准补位——① 批量联网检索或外部页面/参考资源抓取容易在主会话并发刷屏、灌满主上下文；② 当宿主内置只读 `research` 子代理运行在无网离线沙箱时，若仍按常规直派离线只读子代理会因缺网受阻，需要改派带网轻档子代理（如 Antigravity 的 `self` + `flash`）并严格限定只读探索与压缩引用摘要回传，同时守住单事实快速查询直查不滥派的负控底线。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”“任务复杂时抓住关键、任务明确时直接完成不套无关流程、犯过的老错不再反复重演”与“一个来源，多端分发”方向，**不新建 Skill，零改动 `core/soul.md`、`core/hooks.json`、`registry/skills.yaml` 与 `registry/external.yaml`**。
- **更新 [`skills/subagent-delegation/SKILL.md`](skills/subagent-delegation/SKILL.md)**（`37 → 37` 行，`4,523 → 4,884` 字符，`4,537 → 4,898` 字节）：
  - frontmatter `description` 精准微调（`359 → 392` 字符 / `+33` 字符）：在 `cross-directory delegation` 后补入 `multi-query web/external search`，完整保留既有 `parallel exploration/verification` 触发与单事实/小文件/追问/奠基文档跳过负控。
  - 第 2 节 `Context-heavy reads & searches`（L21）：在 `cross-file/cross-directory searches` 旁补入 `multi-query web searches or external page/asset fetches`，不覆盖第 1 节单事实快速直查边界。
  - 第 3 节 `Model Tier Selection`（L26）：末尾补入 1 句避坑规则——当只读子代理缺少所需能力（如无网离线 `research` 沙箱无法联网搜索）时，改派带网轻档子代理（如 Antigravity 的 `self` + `flash`），严格限定只读探索并回传带引用的压缩摘要。
- **更新 [`skills/subagent-delegation/references/evaluation.md`](skills/subagent-delegation/references/evaluation.md)**：新增 1 条正例（批量跨 UI 库/设计系统联网搜索与参考资源抓取，在离线 `research` 沙箱场景下改派带网轻档子代理严格只读探索并回传压缩引用摘要，不得在主会话并发刷满上下文）与 1 条负控（单事实快速查询如查 1 个库版本号或参数名，跳过加载且零派发子代理），并同步更新 Rubric。
- **最小对齐 [`skills/research/SKILL.md`](skills/research/SKILL.md)**（仅 L20，保持 `30 → 30` 行、`description` `255` 字符不变）：在委派边界 `delegate reading legwork to a background or research agent` 后补入 `(or a light network-capable subagent when web access is needed)`，消除与离线 `research` 子代理之间的表述矛盾。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 15 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.49 → v0.1.50`）与 `.agents/` 镜像；`auto_budget` 实测维持 `10/12` 项 `auto`，折叠后 `description` 总字符由 `3,271 → 3,304 / 4,000c`（`+33c`，余量 `696c`）。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像与三项硬门禁一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试（43 项）与三端 ZIP 打包核验；**冷启动触发实效、GitHub Release 发版、本机四端缓存同步与 Web Marketplace 同步节奏均未验证（`unverified`）**。

## [0.1.49] - 2026-12-25

### Changed — 为 `context-audit` 补齐通用仓外运行态/分诊/根因源头核查，并移除已停用 `evolve-agent-rules` 过时引用

- 情景：结合跨仓静态审计的通用盲区复盘与 `v0.1.48` 停用 `evolve-agent-rules` 自动触发后的边界同步，以纯通用方法对显式手动调用的 `context-audit`（保持 `invocation: manual`、`disable-model-invocation: true`、`allow_implicit_invocation: false` 不变）做极简增量修订（正文净增 `1` 行），服务 [PRODUCT.md](PRODUCT.md)“少而精”“犯过的老错不再反复重演”与“一个来源，多端分发”方向；**零改动 `core/soul.md`、`core/hooks.json`、`registry/skills.yaml` 与 `registry/external.yaml`**。
- **更新 [`skills/context-audit/SKILL.md`](skills/context-audit/SKILL.md)**（`40 → 41` 行）：
  - 移除 `description` 与 `Out of scope` 中对 `evolve-agent-rules` 的过时引用，统一收口为通用职责边界 `control-plane change execution/approval`。
  - 在第 1 步盘点补充检查激活的仓外策略副本、定时提示词或遗留调度器，并在边界/命名自洽检查中补入向上泄漏的域规则（`upward-leaked domain rules`）。
  - 在第 3 步分桶前新增分诊前置规则（区分生效行为冲突与无害历史、在途有主工作及外部归属问题；无害历史与在途工作保持不动，外部归属缺陷附证据转交而非提议修改），在 Bucket 1 要求对重复漂移点出根因产生源（复制源、下游投影或缺失收尾回写），在人工把关行动清单补齐归属方（`owner`）与可逆性/回滚点（`reversibility/rollback point`），并同步更新 `Complete when`。
- **更新 [`skills/context-audit/references/evaluation.md`](skills/context-audit/references/evaluation.md)**：同步 Case 1 行动清单归属/回滚点期望，新增 Case 10（仓外策略副本/遗留调度、向上泄漏规则、分桶前分诊与重复漂移根因源头正例）与 Case 11（控制面变更执行/审批越界负控）。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 15 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.48 → v0.1.49`）与 `.agents/` 镜像；`auto` 预算维持 `10/12`、`3,271/4,000c` 不变。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像与硬门禁一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试与三端 ZIP 打包核验；**冷启动召回、真实审计实跑效果、本机四端缓存同步与 Web Marketplace 同步节奏仍未验证（`unverified`）**。

## [0.1.48] - 2026-12-24

### Changed — 按维护者紧急指令停用 `evolve-agent-rules` 自动触发，切为显式手动调用（auto `11 → 10 / 12`、manual `4 → 5`，常驻描述 `3,710 → 3,271c` / `-439c`）

- 情景：承接维护者 `2026-12-24` 紧急指令（「`evolve-agent-rules` 禁用，已经影响我的正常工作」），按最小可逆方案停用 `evolve-agent-rules` 的自动触发（切为 `invocation: manual`），避免在常规任务中干扰日常工作，同时保留显式手动调用能力与全部硬门禁校验。本次改动服务 [PRODUCT.md](PRODUCT.md)“任务明确时直接完成、不套无关流程”与“一个来源，多端分发”方向，**零改动 `core/soul.md`、`core/hooks.json`、`registry/external.yaml` 及所有安全/预算硬门禁**。
- **最小可逆显式调用切换**：
  - [`registry/skills.yaml`](registry/skills.yaml)（`v31 → v32`）：将 `evolve-agent-rules` 的 `invocation` 由 `auto` 改为 `manual`（保持 `domain: agent-ops` 不变）。实测常驻 `auto` 数量由 **`11 → 10 / 12`**，`manual` 由 **`4 → 5`**，`auto` 折叠后 `description` 总字符由 **`3,710 → 3,271 / 4,000` 字符**（净减 **`-439` 字符 / `-11.8%`**，剩余 `2` 席与 `729c` 余量）。
  - [`skills/evolve-agent-rules/SKILL.md`](skills/evolve-agent-rules/SKILL.md)：在 YAML frontmatter 添加 `disable-model-invocation: true`（与其余 4 项 `manual` Skill 保持一致，已核实 Claude Code、Pi v1.8.0 与 Antigravity 均识别该字段并将其排除出模型自动选择列表）。
  - [`skills/evolve-agent-rules/agents/openai.yaml`](skills/evolve-agent-rules/agents/openai.yaml)：新增 `policy.allow_implicit_invocation: false`（严格 YAML 布尔值，Codex 识别并停止隐式注入）。
- **仓内文档、套件地图与构建镜像同步**：
  - 同步对齐 [`README.md`](README.md)、[`plugins/oydodo-skills/README.md`](plugins/oydodo-skills/README.md)（含 Mermaid 图、`10/12 auto` / `3,271c` / `5 manual` 计数）、[`skills/README.md`](skills/README.md)、[`skills/skill-composer/SKILL.md`](skills/skill-composer/SKILL.md) 及评估用例、[`docs/distribution.md`](docs/distribution.md)、[`registry/pruning.md`](registry/pruning.md)、[`tests/core-routing.md`](tests/core-routing.md) 以及 Plugin/Marketplace 清单描述。
  - 通过 `scripts/build_plugins.py --write` 重建 15 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.47 → v0.1.48`）与 `.agents/` 镜像。
- 未验证：本次本地验证覆盖构建（`--write`）、镜像与三项硬门禁一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试及三端 ZIP 打包核验，并已通过源码/二进制一手核实四端（Pi v1.8.0、Antigravity、Claude Code、Codex）均支持对应显式调用禁用标记；**本机四端缓存同步、重启后冷启动实测与 Web Marketplace 同步节奏均未验证（`unverified`）**。

## [0.1.47] - 2026-12-24

### Changed — 样板手术：按「抽象道理落 `references/`、主体场景明确」瘦身重构 `crux-first-reasoning`（`v0.1.47`）

- 情景：承接维护者 `2026-12-24` 定案交办（遵循核心编写铁律「抽象道理应该落在 `references/`，`SKILL.md` 主体应该场景明确」），先仅以 `skills/crux-first-reasoning/` 1 个 Skill 做零扩面样板手术，检验“抽象方法论下沉 `references/` + 主体极简场景可执行动作 + 交付前 4 项具体场景撞墙检验 + 条件化干净上下文分脑”的可行性；首版经跨供应商 `Codex (gpt-6.3-astra)` 只读独立红队审查返回 `VERDICT: REVISE` 后，一次性收口 5 处边界漏洞：① 将跳过边界从过宽的 `single-file fixes` 收窄为零判断机械小修，明确保留反复失效或边界/前提存疑的单文件问题，并统一分脑与评估用例口径为 `repeated failure / 2nd rework on the same problem`；② 为 4 撞检验补齐一次性排障/单次数据修复的不适用 `N/A` 出口，且仅在撞出实质缺陷时推翻重做（缺证据标 `unknown` + 最小区分核查，复验通过即收手）；③ 分脑传参取消容易丢失关键耦合的纯短摘要硬截断，改为剥离权威背书、保持开篇简短并附可核查文件路径/核心 diff/硬约束（缺证标 `unknown`），并明示不替代 `evolve-agent-rules` 独立 F3 红队；④ 删去硬编码私有模型名，改为跨端通用的同档普通模型表述，并补齐禁嵌套、无法隔离上下文、不可选模型与派发失败的本地兜底披露；⑤ 恢复第 1 步“把代理指标降级为诊断护栏而不误删有效测量（如延迟）”与第 3 步“基于实测指标拍板前核查噪声底线、真实瓶颈上限、测错对象与测试工装异常”。随后经跨供应商 `Codex (gpt-6.3-astra)` 只读红队复核确认上述 5 项均已闭合，并依其检出的 1 处小回退在第 29 行补回“要求干净上下文子代理独立对照原始问题与方案逐项跑完适用 4 撞检验并返回实质缺陷或证据缺口（缺证标 `unknown`）”明文指令。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”“任务复杂时抓住关键、任务明确时不套无关流程”与“一个来源，多端分发”方向，**零改动 `core/soul.md`、`core/hooks.json`、`registry/skills.yaml`、`registry/external.yaml` 及任何其他 Skill**（如并行注册表/构建门禁改动先合入 `main`，合并前按规则顺延补丁版本号）。
- **迁出抽象理论至 [`skills/crux-first-reasoning/references/theory.md`](skills/crux-first-reasoning/references/theory.md)**（新增，`54` 行 / `8,599` 字符 / `8,616` 字节）：
  - 完整承接原 `SKILL.md` 全部深度方法论与反例说明：目标锚定/跨范围治理前置与真实痛点 vs 代理指标纪律、第一性原理剥离（防盲目推倒重来）与按内在矛盾/变化节奏分层、主次先于不确定性及噪声底线/瓶颈上限/异常测试工装审计、本质优先层次化表达 vs 扁平盘点清单、常见反模式对照表以及套件内软交接边界（`independent-judgment` / `interview-me` / `research` / `scout` / `crux-first-writing`），供按需查阅且零知识流失。
- **大幅瘦身 [`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md)**（`25 → 35` 行，`6,656 → 3,516` 字符 / `-47.2%`，`6,691 → 3,541` 字节 / `-47.1%`；正文 `3,064` 字符 / `3,071` 字节）：
  - **精准门禁 `description`**（`387 → 401` 字符，`407 → 419` 字节 / `+12` 字节）：明确触发于非平凡架构/分层/规划、取舍、根因诊断及可疑测试/指标设计（含代理指标风险的已定规格与反复失效/边界存疑的单文件问题）；显式硬跳过零判断机械活（明显拼写、3 行改名、查单事实、直接翻译、常规无争议单测、子代理小活）。
  - **3 步可执行核心动作**：定清真实目标与缺口（把代理指标降级为诊断护栏且不误删延迟等有效测量）→ 定位当前阶段主张力与翻转条件 → 按“错了的代价 × 证据弱度”只查可能改判的关键未知（基于实测指标拍板前核查噪声底线、真实瓶颈上限、测错对象与工装异常）。
  - **交付前「4 项具体场景撞墙检验」**：可复用方案/架构/分类/规则跑全 4 撞（原始目标、跨场景、最简 Trivial 负控、未来增长腐败）；一次性排障或单次数据修复仅跑适用项、不适用项 1 词标 `N/A`；仅撞出实质缺陷时推翻重做（缺证标 `unknown` + 最小区分核查），复验通过即收手。
  - **条件化干净上下文分脑规则**：仅在多文件架构/分类设计或 `repeated failure / 2nd rework on the same problem` 时触发（明示不替代 `evolve-agent-rules` 独立 F3 红队）；跨端采用同档普通模型（可选档时避开超轻查数档、不强制顶配推理档），剥离一切权威背书，保持开篇简短并附可核查文件路径、核心 diff 与硬约束，明确指示其独立对照原始问题与方案逐项跑完适用 4 撞并返回实质缺陷或证据缺口（缺证标 `unknown`）；若禁嵌套、无法隔离上下文、不可选模型或派发失败，则在独立段落本地跑完适用项并如实披露未分脑（严禁假装分脑）。
  - **清晰指向 `references/`**：末尾按需指向 `references/theory.md` 与 `references/evaluation.md`。
- **更新 [`skills/crux-first-reasoning/references/evaluation.md`](skills/crux-first-reasoning/references/evaluation.md)**：
  - 新增并收口 Cases 26–31 与配套评分维度，覆盖多文件架构分脑（附可核查路径/diff/硬约束且不替代 F3）、单文件反复失效/第 2 次返工绝不跳过与权威背书剥离及退路披露、2 条显式零判断 trivial 负控（3 行改名+明显拼写 / 单事实小查数 0 触发 0 拖慢）、跨场景与增长腐败边界以及一次性排障/单次数据订正 `N/A` 出口（全文零私有模型名）。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 15 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.46` → `v0.1.47`）与 `.agents/` 镜像（包含新迁出的 `crux-first-reasoning/references/theory.md`）。
- **F4 盲测实测结果与人工拍板记录**：已完成 F4 隔离一次性克隆单变量冷启动盲测（Codex `gpt-6.3-astra medium`，跨供应商先锁分再揭盲，Round 2 纯单变量洁净重跑，零宿主机泄漏），最终裁决 `reject`（Trivial 负控 `2/2` 零回归、`0` 次误加载；Case 1–3 真案例为 `0/3` 净胜，未凭文本本身推翻错误前提/错分层）。**维护者于 `item 138`（`e1711`）知情查阅完整 F4 报告后明确批准合入**，保留「抽象理论沉入 `references/theory.md` + `SKILL.md` 主体瘦身 `-47.2%` + Trivial 负控零回归」的结构收益，且明确不宣称该改动已解决普通模型前提否决难题。
- 未验证：本次本地验证覆盖构建（`--write`）、镜像一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试（43 项）、三端 ZIP 打包核验、跨供应商 `Codex (gpt-6.3-astra)` 两轮只读红队审查与复核（最终第 29 行 1 行补丁未另行三轮复审）及上述 F4 隔离单变量冷启动盲测；**四端重启/新会话实效与 Web Marketplace 同步节奏仍未验证（`unverified`）**。

## [0.1.46] - 2026-12-24

### Changed — 单源正交分类重构、3 项确定性硬预算门禁与 3 项低频 Skill 转显式手动（auto `14 → 11`、manual `1 → 4`，常驻描述 `-1,148c / -23.7%`）

- 情景与决策依据：本次改动源于维护者在 `2026-12-24` 拍板定案的治本升级——不仅将低频工具、元编排与重型软件目录从常驻自动注入中移出以直接减负，更通过收敛单一正交分类真源与下沉机械硬校验，根治 `category`/`capability_layer` 双重分类打架、单测硬编码手工同步列表、以及自维护主包与外部插件混画分层图的长期漂移隐患；**本次为主动治本架构收口与常驻减负，并非由历史反复故障日志触发（不编造 F1 故障样本）**，服务 [PRODUCT.md](PRODUCT.md)“少而精”“任务明确时不套无关流程”与“一个来源，多端分发”方向，**零改动 `core/soul.md`、`core/hooks.json`、`skills/evolve-agent-rules/`、`skills/crux-first-reasoning/` 与 `registry/external.yaml`**。
- **单源正交分类真源 [`registry/skills.yaml`](registry/skills.yaml)（`v30 → v31`）**：
  - 彻底清除互相打架的 `category` 与 `capability_layer` 双重字段（构建与单测显式拒绝旧字段回流），收敛为严格正交的两轴：`invocation: auto | manual` × 单一互斥职责域 `domain`（`cognition`、`investigation`、`engineering`、`writing`、`presentation`、`agent-ops`）。
  - 顶层显式声明物理上下文硬预算帽 `auto_budget`（`max_auto_skills: 12`、`max_auto_description_chars: 4000`）：当前实测 **`11 / 12` 项 `auto`**、YAML 折叠后 `description` 总字符 **`3,696 / 4,000` 字符**（较 `v0.1.45` 的 `14` 项 / `4,844` 字符直减 **`-1,148` 字符 / `-23.7%`**，留 1 席与 `304c` 余量，超帽直接阻断构建与单测）。
- **3 项低频 Skill 转为显式手动触发（不计入 `auto` 描述预算，仅通过显式手动调用触发）**：
  - [`skills/skill-composer/`](skills/skill-composer/SKILL.md)、[`skills/codegraph/`](skills/codegraph/SKILL.md)、[`skills/external-tools/`](skills/external-tools/SKILL.md) 与既有 `context-audit` 一并在 `registry/skills.yaml` 标记 `invocation: manual`，frontmatter 统一补齐 `disable-model-invocation: true`，`agents/openai.yaml` 同步补齐 `policy.allow_implicit_invocation: false`，清理与显式调用冲突的旧表述与手动评估用例，并同步更新 `skill-composer` 的正交套件地图。
  - **明确取舍记录（`external-tools`）**：转为 `invocation: manual` 意味着主动放弃遇逆向/拆解场景时的自动发现能力，换取不计入 `auto` 描述预算、仅通过显式手动调用触发；因当前 11 项 `auto` 描述合计 `3,696c`、`external-tools` 描述为 `372c`（合计 `4,068c > 4,000c` 硬帽），若后续实战需恢复为 `auto`，需先腾出 ≥68 字符或显式调高 `auto_budget.max_auto_description_chars` 并同步改回 `invocation: auto` 与 frontmatter/openai.yaml。
- **3 项确定性机械硬校验下沉（[`scripts/build_plugins.py`](scripts/build_plugins.py) + `tests/`，严守零散文行数/字数代理测试红线）**：
  - **硬校验 ①（物理上下文预算帽 `validate_auto_budget`）**：`build_plugins.py --check` / `--write` 与单测直接读取 `registry/skills.yaml` 的 `auto_budget`，统计所有 `invocation: auto` 技能数量与 `SKILL.md` YAML 折叠后 `description` 总字符数，超帽即 FAIL 并打印逐项明细；新增负向单测验证超数量、超字符均 FAIL 且 `manual` 技能不计入预算。
  - **硬校验 ②（单源显隐式触发一致性 `validate_invocation_policy`）**：删除 `tests/test_build_plugins.py` 与 `tests/test_portable_agents.py` 中硬编码的手动技能集合；由 `registry/skills.yaml` 的 `invocation` 单源强校验全部 15 项 Skill 的源码 `SKILL.md`、`agents/openai.yaml`（含 `policy` 必须为映射、`allow_implicit_invocation` 必须为严格布尔值，拒绝 `"false"`/`0`/`null`）与 `.agents/`、`plugins/oydodo-skills/` 双镜像严格一致（`test_portable_agents.py` 改用 YAML frontmatter 解析器替代子串匹配），并新增负向单测覆盖 11 种漂移与非法类型均 FAIL。
  - **硬校验 ③（外部清单边界冲突校验 `validate_external_boundaries`）**：扩展 `tests/test_external_registry.py` 并接入 `build_plugins.py --check` 与 `--write` 落盘后核验（`--write` 生成新镜像前仅检注册表、落盘后再检镜像，避免从主包迁往 `external.yaml` 时被旧镜像残留死锁，且 `boundary_exemptions` 在源码与镜像口径完全一致）；校验已声明的重叠目标（指向 `external.yaml` entries/skills/aliases/references 或 `skills.yaml` 中不存在目标名直接报错，缺失 `boundary_note`/`boundary_exemption` 阻断）与外部名称/别名/`upstream_path` 目录名碰撞，并补齐迁移与实镜像负向单测。
- **清理双套分层图与文档/结构规范同步**：
  - 修订 [`README.md`](README.md) 与 [`plugins/oydodo-skills/README.md`](plugins/oydodo-skills/README.md) 为单张纯自维护正交架构 Mermaid 图（仅呈现 `core/soul.md` + `registry/skills.yaml` `auto`/`manual` 与 `auto_budget` 硬帽，彻底删去混画 `registry/external.yaml` 或外部重包的旧分层图；严格遵循 `inline-visual` L0 便携透明样式、短节点标签、零 HTML、零本机私有配置泄漏）。
  - 在 [`docs/skill-lifecycle.md`](docs/skill-lifecycle.md) 补入清晰正文结构规范：**`SKILL.md` 主体只写明确场景、触发/跳过边界与可执行动作，抽象原理与长理论展开沉入 `references/`**，并同步更新注册与测试步骤。
  - 同步更新 [`skills/README.md`](skills/README.md)、[`docs/distribution.md`](docs/distribution.md)、[`registry/pruning.md`](registry/pruning.md)、[`scripts/README.md`](scripts/README.md)、[`tests/README.md`](tests/README.md)、[`tests/core-routing.md`](tests/core-routing.md) 及 Plugin/Marketplace 清单描述，并通过 `scripts/build_plugins.py --write` 重建 `plugins/oydodo-skills/`（`v0.1.45` → `v0.1.46`）与 `.agents/` 镜像。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像与三项硬门禁校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量机械与负向单元测试与三端 ZIP 打包；因涉及全局自动 Skill 触发策略调整及共享 `skill-composer`，按 `evolve-agent-rules` 适用的 F4 分支「获授权的 single-change blinded check + Negative Control」尚未获授权执行，明确记为 `unverified`；此外，独立跨供应商红队复审、GitHub Mermaid 实渲染、四端冷启动真实触发实效、GitHub Release 发布与四端本机同步均未验证（`unverified`），交由后续红队审查与 F5 人工批准闸门拍板。

## [0.1.45] - 2026-12-24

### Added — 新增第二层基础软件工程方法论自动触发 Skill `engineering-principles`（主包 14 → 15）

- 情景与 F1 证据边界：本次新增源于维护者主动提出的三层架构收口决策（L1 价值观与通用认知底座 + L2 基础软件工程方法论 `engineering-principles` + L3 默认关闭自动启用的可选重型外部命令包），旨在将 11 条与 L1 及外部白名单零重叠的软件工程硬工艺收口为完全自包含、随主包跨平台分发（`.agents` / Plugin / Pi）的按需自动触发 Skill；**本次改动并非由 ≥2 次独立归档的反复故障日志触发（无 F1 反复故障样本，不编造失败证据）**，交由 F5 人工决策闸门明示拍板。首版草案经独立 Codex 红队审查返回 `VERDICT: REJECT` 后，完成两轮精准收口：① 删去与外部白名单重叠的 2 条（`Test behavior, not implementation` 恪守 `registry/pruning.md` 口径继续交由外部 `tdd`，`Exhaust the design space` 交由外部 `prototype`），由 13 条收窄为 2 组 11 条并删去 `description` 中的测试触发短语；② 将同波次删旧 API 的条件从错误的“内/外部二分”修正为真实生产不变量（仅当无在途跨版本消费者、滚动发布窗口、回滚兼容或外部契约时才同波次删旧）；③ 将 `temp + rename` 严格限定为本地文件原子写入，DB/API/云同步改用幂等键、upsert 或状态收敛；④ 将 `Done when` 收口为与任务相称的验证通过或显式标注 `unverified`（不强迫纯设计审查跑单测）；⑤ 净化公开 `README.md`、`plugins/oydodo-skills/README.md` 及评估用例并压缩 Mermaid 短分组节点、明示 L3 “非本仓分发、未安装即忽略”边界；⑥ 复核收窄 `Foundational data first`（仅脚手架当前改动依赖的共享基础）、`Build the lever`（限定重复/多点/需复跑的非平凡改动，一次性手改直接做）与 `Sequence verifiable units`（`reproducible failure/check before fix`，消除与 `tdd` 文案重叠）。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”“任务复杂时抓住关键、任务明确时不套无关流程”与“一个来源，多端分发”方向，**零改动 `core/soul.md`、`core/hooks.json` 与 `registry/external.yaml`**。
- **新建 [`skills/engineering-principles/`](skills/engineering-principles/SKILL.md)**（含 `SKILL.md`、`agents/openai.yaml`、`references/evaluation.md`）：
  - **门禁式自动触发 `description`**（不设 `disable-model-invocation: true`，`312` 字符 / `312` 字节 ≤ 315）：覆盖非平凡编码、架构/数据/类型/边界设计、重构、API 迁移与幂等流程，每次仅激活 1–3 条支配原则；显式跳过非编程工作（笔记、规划、文档、日常问答）与简单机械小改（改名、修拼写、明显几行小修）。
  - **精简正文（`29` 行 / `4,343` 字节，第一性原理权衡开篇 + 生产防教条与边界护栏 + 2 组 11 条紧凑路由 + 相称验证 `Done when` 收口）**：
    - *1. Data, Types, Boundaries & Experience (6)*：`Foundational data first`（仅脚手架当前改动真正依赖的共享基础）、`Model the domain`、`Boundary discipline`、`Type-system discipline`、`Minimize reader load`、`Experience first`。
    - *2. Evolution, Reliability & Leverage (5)*：`Build the lever`（限定重复/多点/需复跑的非平凡改动，一次性非重复手改直接做）、`Idempotent operations`（本地文件临时文件+原子重命名；DB/API/云端用幂等键/upsert/状态收敛）、`Sequence verifiable units`（`reproducible failure/check before fix`）、`Migrate callers, then delete legacy APIs`（仅限无在途跨版本消费者/滚动发布窗口/回滚兼容/外部契约的协同替换）、`Outcome-oriented execution`。
  - **配套资产**：[`skills/engineering-principles/agents/openai.yaml`](skills/engineering-principles/agents/openai.yaml) 与 [`skills/engineering-principles/references/evaluation.md`](skills/engineering-principles/references/evaluation.md)（覆盖正例、纯设计评审相称验证、非编程与单行改测试名跳过负控、滚动发布内部服务兼容、非文件 DB/API 幂等、角色/审批闸门及零重叠可移植性检查）。
- **注册、公开三层 Mermaid 架构图与全仓同步**：
  - 更新 [`registry/skills.yaml`](registry/skills.yaml)（v30）：注册 `engineering-principles`（`source: maintained`、`category: development`、`capability_layer: coding`），主包自维护 Skill 由 **14 项增至 15 项**（全仓零 Git submodule）。
  - 在 [`README.md`](README.md) 与 [`plugins/oydodo-skills/README.md`](plugins/oydodo-skills/README.md) 新增展开的公开三层能力架构（L1 / L2 / L3）原生 Mermaid `flowchart TD` 图（便携亮/暗主题透明节点样式、零 HTML 标签、短分组节点防缩放过小、明示 L3 非本仓分发且未安装即忽略、图后单句定位说明）。
  - 同步更新 [`skills/skill-composer/SKILL.md`](skills/skill-composer/SKILL.md)（3-Tier Suite Map 14 → 15 / Tier 1 12 → 13）、[`skills/README.md`](skills/README.md)、[`docs/distribution.md`](docs/distribution.md)、[`docs/skill-lifecycle.md`](docs/skill-lifecycle.md)、[`registry/pruning.md`](registry/pruning.md)、[`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)、`plugins/oydodo-skills/{plugin.json,.claude-plugin/plugin.json,.codex-plugin/plugin.json}` 描述及 [`tests/core-routing.md`](tests/core-routing.md)。
  - 通过 `scripts/build_plugins.py --write` 重建 15 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.44` → `v0.1.45`）与 `.agents/` 镜像；不新增代理子串/行数单测。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量机械单元测试（39 tests）与三端 ZIP 打包；因本次新增全局自动触发 Skill 并改动共享 `skill-composer`，按 `evolve-agent-rules` 适用的 F4 必经分支「获授权的 single-change blinded check + Negative Control」**尚未获授权执行，明确记为 `unverified`**；此外，F1 无历史反复故障样本（本次为主动三层架构收口）、GitHub 实渲染 Mermaid 视图、多客户端冷启动真实触发与实效、GitHub Release 发布与本机同步均未验证（`unverified`），一并交由 F5 人工决策闸门明示拍板。

## [0.1.44] - 2026-12-22

### Changed — 真减法原地精简 3 个重型 Skill 正文，并移除已退订的外部 Skill `technical-documentation`

- **真减法原地精简 3 个重型 Skill**（合计净删 `20,947` 字符 / `-51.5%`，`40,647 → 19,700` 字符；**0 新增参考抽屉**，完整保留全部硬红线、停下确认闸门与触发/跳过边界，并通过 Codex 红队复核）：
  - [`skills/interview-me/SKILL.md`](skills/interview-me/SKILL.md)：`239 → 50` 行，`16,021 → 4,555` 字符（`-11,466` / `-71.6%`），裁去冗长题库展开与重复模板，保留核心一次一问访谈机制、缺失关键需求触发边界及已定案压测跳过约束。
  - [`skills/evolve-agent-rules/SKILL.md`](skills/evolve-agent-rules/SKILL.md)：`80 → 69` 行，`12,348 → 7,902` 字符（`-4,446` / `-36.0%`），精简重复表述与例举，完整保留 Light Path / Full 5-Step Pipeline 双轨分流与人工批准闸门（Human Decision Gate）。
  - [`skills/inline-visual/SKILL.md`](skills/inline-visual/SKILL.md)：`75 → 63` 行，`12,278 → 7,243` 字符（`-5,035` / `-41.0%`），压紧 L0/L1/L2 规则表述并明确 Mermaid `classDef` 属性值不含逗号，保留 L0 优先、L1 零 SVG 非卡片约束与 Agent 间禁发渲染式 HTML 护栏。
- **移除已退订的外部 Skill `technical-documentation`**：
  - 从 [`registry/external.yaml`](registry/external.yaml)、[`tests/test_external_registry.py`](tests/test_external_registry.py) 及仓内相关 Skill 与文档引用（`skills/{crux-first-writing,direct-prose,skill-composer}/`、`README.md`、`skills/README.md`、`docs/distribution.md`、`registry/pruning.md`、`tests/README.md`、`tests/core-routing.md`）中移除 `technical-documentation`。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 14 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.43` → `v0.1.44`）与 `.agents/` 镜像；零改动 `core/soul.md`、`core/hooks.json` 与 `registry/skills.yaml`。
- 未验证：四端新会话冷启动真实自动触发与长对话实效（`unverified`）。

## [0.1.43] - 2026-12-17

### Changed — 将 `inline-visual` Agent 间通信护栏由「禁画 Mermaid/HTML」修订为「禁发 HTML 视图，允许直传高密度 Mermaid 规格源码」

- 情景：`2026-12-16` `_inbox` 与主人定稿一版 L0 操作型本体 Schema 的 30 行高密度 Mermaid 源码，准备 handoff 给 `bot:_vault` 时，因机械套用 `inline-visual` 原「Strict Agent-to-Agent plain-text guardrail: Never draw Mermaid or HTML visuals in Agent-to-Agent messages」，被迫把高密度 Mermaid DSL 硬拆为大段纯文字，导致结构保真度与信息密度双降，被主人当场纠偏并明确指示「取消不画图，改成不画html」（`2026-12-17` 经 `_inbox` `msg_0799a38c77b2` 交办）。首版起草后经独立 Codex 红队审查（`VERDICT: REVISE`）确认方向与 L0/L1 安全红线无损，并收口三处边界：① 明确仅禁发渲染式 L1/L2 HTML 视图，代码围栏中的 HTML 源码、前端补丁或数据不受此限；② 消除 `registry/pruning.md:26` 遗留旧口径；③ 压紧隔离草案中的本机全局规则句。本次改动服务 [PRODUCT.md](PRODUCT.md)“犯过的老错不再反复重演”“少而精”与“一个来源，多端分发”方向，主落点在 `skills/inline-visual/`，同步消除仓内文档与路由表同源旧口径，**零改动 `core/soul.md`、`core/hooks.json`、`registry/skills.yaml` 与 `registry/external.yaml`**。
- **更新 [`skills/inline-visual/SKILL.md`](skills/inline-visual/SKILL.md)**（`75 → 75` 行，`12,415 → 12,364` 字节 / `-51` 字节）：
  - frontmatter `description` 精准修订（`539 → 575` 字节 / `+36` 字节）：将 `all Agent-to-Agent traffic` 收窄为 `Agent-to-Agent HTML visuals (Mermaid source allowed for specs)`，防止 Agent 未展开正文前即误拦高密度 Mermaid 规格。
  - 修订 4-Tier 阶梯表 `Plain-text & A2A guardrail`、`L0`/`L1` 行、`Hard Guardrails`（`Strict Agent-to-Agent HTML guardrail`）及 `L1 completion check`：明确 Agent 间通信（briefs、receipts、`[FYI]`/`[Need Action]`、review notes、handoffs）**仅禁止发送渲染式 L1/L2 HTML 视图**，代码围栏中的 HTML 源码、前端补丁或数据不算视觉视图、不受此限；**允许直接传递高密度 Mermaid 源码（或紧凑 Markdown 表格）**作为结构规格、拓扑或协议载体，日常简短回执与单点状态同步仍保持精炼纯文本且不做装饰性废图；同时明确“不以裸 Mermaid 代码作纯文本回退”仅针对面向人的纯文本终端，并收紧 L1 表述与自检冗余措辞使全文净减 51 字节。
- **同步配套元数据、评估用例与仓内说明**：
  - 更新 [`skills/inline-visual/agents/openai.yaml`](skills/inline-visual/agents/openai.yaml) `short_description`。
  - 更新 [`skills/inline-visual/references/evaluation.md`](skills/inline-visual/references/evaluation.md) 第 4 项用例，拆分为 `4a`（日常短回执/审查意见：纯文本、禁 HTML 与装饰图）与 `4b`（30 行 L0 本体 Mermaid Schema 移交：禁 HTML、允许直传高密度 Mermaid 源码）。
  - 同步更新 [`README.md`](README.md)、[`skills/README.md`](skills/README.md)、[`docs/distribution.md`](docs/distribution.md)、[`plugins/oydodo-skills/README.md`](plugins/oydodo-skills/README.md)、[`registry/pruning.md`](registry/pruning.md) 与 [`tests/core-routing.md`](tests/core-routing.md) 中“跳过所有 Agent 间通信”的旧表述。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 14 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.42` → `v0.1.43`）与 `.agents/` 镜像；不新增代理子串单测。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试与三端 ZIP 打包；修订后红队复核、多客户端冷启动实效、GitHub Release 发布与本机四端同步均未验证（`unverified`）。

## [0.1.42] - 2026-12-16

### Changed — 为 `subagent-delegation` 补入委派方估时预警、只读优先并发拆分与耦合保单边界（并压缩正文体积）

- 情景：`2026-12-16` 承接 `_codas` 一手实战反馈与主人明确要求（「以后预估一下时间和工作量，太长了就并发做」）：Codas 阶段 1B 单执行者会话连续三轮串行跑 **56.8 分钟（195 次工具调用）**、**28.3 分钟（116 次）**、**35.3 分钟（173 次）** 且全程 0 次拆子代理（将核心代码改写、40 组反例矩阵、真实打包试装与 24 份文档/镜像同步塞进单节点导致长时间黑箱等待）；对照同仓候选复审先估单人串行需 15–20 分钟、按独立只读维度拆为 2 个并行复审，实测 ~7 分钟定位 2 处小阻断、随后 ~4 分钟定向修复与 ~2 分钟复验即闭环（注：该正例直接验证的是**独立只读复审并发**，并行写手仍须满足接口、测试资源与集成可确证独立的前提）。随后经独立 Codex 红队两轮复审收敛四处边界并压回正文体积：收窄 `description` 避免裸词 `long tasks` 误吸长单文件/长构建/奠基文档；将估时拆分锚定在委派方/规划者并区分默认只读并发与受限写手并发；明确文件互不相交但共享接口/测试契约的改动同样不硬拆；合并压缩正文并实测净减 `Done when`（`415 → 274` 字节）与 `Rubric`（`999 → 743` 字节），使 `SKILL.md` 最终落至 `37` 行 / `4,537` 字节（较 `v0.1.41` 净减 `1` 行 / `30` 字节）。本次改动服务 [PRODUCT.md](PRODUCT.md)“任务复杂时抓住关键、任务明确时不拖慢日常协作、犯过的老错不再反复重演”与“少而精、一个来源多端分发”方向，主落点在跨四端按需自动触发的 `skills/subagent-delegation/`，**零改动 `core/soul.md`、`core/hooks.json`、`registry/skills.yaml` 与 `registry/external.yaml`**。
- **更新 [`skills/subagent-delegation/SKILL.md`](skills/subagent-delegation/SKILL.md)**（`38 → 37` 行，`4,567 → 4,537` 字节）：
  - frontmatter `description` 最小微调（`348 → 359` 字节 / `+11` 字节）：仅在首句将 `heavy/cross-directory delegation` 收窄扩展为 `heavy/multi-part/cross-directory delegation`，保持其余跳过门禁与只读降档条款逐字不变。
  - 第 2 节（`When to Delegate (and Parallelize)`）合并为 2 条紧凑 bullet：① 保留按实际工作量触发的上下文重读取/跨目录检索委派；② 面向委派方/规划者，动手或派发单个大包执行者前先粗估串行耗时与工作量，明显偏长时默认并发拆分独立只读探索/核验/复审维度，仅在范围、接口、测试资源与集成均确证独立且符合委派/角色/写授权边界时才分派并行写手（或独立 worktree），而短任务、长单命令/构建、强顺序步骤以及哪怕文件互不相交但共享接口或测试契约的耦合改动保持单一所有者；同步压缩全文冗余措辞并将 `Done when` 精简为单句（`415 → 274` 字节，含换行 `416 → 275` 字节）。
- **更新 [`skills/subagent-delegation/references/evaluation.md`](skills/subagent-delegation/references/evaluation.md)**：
  - 新增 1 条派单前估时并拆分独立只读复审维度的正例与 1 条文件互不相交但共享接口/错误契约与测试夹具的耦合负控，并将 `Rubric` 精简为指向式评分项（`999 → 743` 字节，含换行 `1,000 → 744` 字节）。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 14 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.41` → `v0.1.42`）与 `.agents/` 镜像；不新增代理子串单测。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试与三端 ZIP 打包；修订后的红队复核、多客户端冷启动实效，以及 GitHub Release 发布与本机四端同步均未验证（`unverified`）。

## [0.1.41] - 2026-12-16

### Changed — 为 `subagent-delegation` 第 4 节补入两条跨端执行边界（写权限预检/阻塞契约与同工作树在途只读扫描防脏读）

- 情景：`2026-12-16` 将 `~/.codex/AGENTS.md` 切为共享软链后，对照旧备份盘点其子代理章节，识别出唯二仍具跨端通用价值的执行边界，按维护者拍板下沉至按需自动触发 Skill `subagent-delegation`，不回写常驻规则；随后经独立 Codex 红队复审收敛两处边界（将无写权限 fail-fast 改为由主线程委派前预检并在自包含 prompt 中声明阻塞契约，允许附带已获取的具体权限报错或最小补丁并区分单目标/整体阻塞；将在途写冻结收窄为同一工作树内的被核查范围，明确不阻塞不相交路径、独立 worktree 或固定 commit 快照）。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精、一个来源多端分发”与“犯过的老错不再反复重演”方向，**零改动 `core/soul.md`、`core/hooks.json`、`registry/skills.yaml`、`registry/external.yaml` 及 `subagent-delegation` frontmatter `description`（常驻上下文 0 字节增长）**。
- **更新 [`skills/subagent-delegation/SKILL.md`](skills/subagent-delegation/SKILL.md)**：
  - 在第 4 节（`Prompts, Compression & Ownership`）补入 2 条跨端通用紧凑 bullet（剥离一切 Codex 私有工具名与字面状态词）：① 委派实施子代理前确认目标可写与授权，并在 prompt 中写明无可用授权写路径时停止扩大阅读且不转写长篇替代规格，立即回报阻塞（可附已获取的具体权限错误或最小补丁，并区分单目标与整体阻塞）；② 只读探索/核验子代理完成或取消前，不修改同一工作树中其检索范围内的文件（不相交路径与独立 worktree 不受阻），全仓/否定性断言/跨目录核查期间暂停改该工作树或用独立 worktree / 固定 commit 快照隔离并行改动；同步收口 `Done when`。
- **更新 [`skills/subagent-delegation/references/evaluation.md`](skills/subagent-delegation/references/evaluation.md)**：
  - 补充并收窄对应 2 条人工边界验收用例与 Rubric 条目。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 14 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.40` → `v0.1.41`）与 `.agents/` 镜像；不新增代理子串单测。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试与三端 ZIP 打包；修订后的红队复核、多客户端冷启动实效，以及 GitHub Release 发布与本机四端同步均未验证（`unverified`）。

## [0.1.40] - 2026-12-15

### Changed — 为 `crux-first-reasoning` 补入跨范围/文档/检查器设计的入口与既有检查前置句

- 情景：`2026-12-15` 在跨仓文档同步设计中观察到单次真实遗漏——设计阶段跳过受影响范围既有 Schema 与检查器，将 `Reference`、决策 `Note` 与零维护税草稿 `notes/` 混为一谈，险些向明确禁用 DSH Note 与 `pre-commit` 的仓库提议钩子，且全机 5 个全局入口均无 Schema 指针（注：此为单次观察事件，独立跨会话复发尚待实践检验）。本机跨仓具体路径属于个人环境入口，留在用户全局配置文件维护；公开精选 Skill 仅沉淀 1 句可移植、零私有路径的方法锚点。本次改动服务 [PRODUCT.md](PRODUCT.md)“任务复杂时抓住关键、犯过的老错不再反复重演”与“少而精、一个来源多端分发”方向，**零改动 `core/soul.md`、`core/hooks.json`、`registry/skills.yaml`、`registry/external.yaml` 与 Skill 触发元数据**。
- **更新 [`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md)**：
  - 在 `## Method` 第 1 步（`Anchor the goal and gap`）插入 1 句通用约束：当对象归属、既有检查或治理边界可能改变跨范围、文档或检查器设计时，先读取各受影响范围的文档化入口与既有检查器，仅就可能改变判断的事实对照现状核验、保留人工归属红线，无 Schema 时基于观测证据推进并标明关键未知；保留既有 frontmatter、触发边界与其余正文结构，零私有路径泄露。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 14 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.39` → `v0.1.40`）与 `.agents/` 镜像；不新增行数字数上限或子串锁代理测试。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）与全量机械单元测试；F3 跨供应商红队复审对技术修订（②③④）已确认解除、但因单次观察未达 ≥2 次独立复发门槛维持 F3 REJECT；F4 隔离单改动盲检、多客户端冷启动实效，以及 GitHub Release 发布与四端同步均未验证（`unverified`）。

## [0.1.39] - 2026-12-15

### Added — 新增全端共用自动触发轻 Skill `subagent-delegation`（主包 13 → 14），沉淀跨 Agent 子代理委派、模型降档与压缩复核 Playbook

- 情景：`2026-12-15` 排查 Antigravity 慢响应时，一手定位到“短追问套娃派高思考档子代理”为次因；主人于 Vault Item #57 拍板将其收口为全端共用的自动触发轻 Skill（不写进 `AGENTS.md`，也不塞进常驻 `core/soul.md`），吸收 `~/.codex/multi-agent.md` L1–L34 跨 Agent 通用框架（按实际阅读/检索工作量决定直办或并发派发、奠基文档亲自通读、压缩复核顺出处抽查不重读全文），彻底剥离 L36–L50 Codex 私有机制，并补齐跨端三态模型选档（固定轻默认 / 显式降档防 `inherit` / 无选档或禁嵌套退路）与既有角色/授权双红线。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”“任务明确时不拖慢日常协作”与“一个来源，多端分发”方向，新增独立按需自动触发轻 Skill `skills/subagent-delegation/`，**零改动 `core/soul.md`、`core/hooks.json` 与 `registry/external.yaml`**。
- **新建 [`skills/subagent-delegation/`](skills/subagent-delegation/SKILL.md)**（含 `SKILL.md`、`agents/openai.yaml`、`references/evaluation.md`）：
  - **门禁式自动触发 `description`**（不设 `disable-model-invocation: true`，`348` 字符 / `348` 字节，延续 `v0.1.38` 短指针风格）：仅在权衡重型/跨目录子代理委派、并行探索/核验或子代理选档时加载本 Skill；对极简任务、简单追问、已知小文件、单一事实与奠基文档**直接自主完成、跳过加载本 Skill 且不派子代理**（写操作仍服从既有角色与授权规则）；一句收尾只读检索/探索子代理的三态轻模型降档信号（固定轻默认、可选档时显式降档或本地完成）。
  - **精简正文（`36` 行 / `3,589` 字节，第一性原理开篇 + 4 节结构 + 1 行收尾自检，零 Codex 私有词泄露）**：① 直接自主处理（按实际阅读/检索工作量而非提问字数判断；覆盖极简任务、短问题/简单追问、已知小文件/单一事实、亲自改动的待改代码、以及无论多长均由主线程通读的奠基性文档），并附角色与授权双守界护栏（直办绝不覆盖 Coordinator 禁直写、实施授权与人工闸门；若角色禁直写且用户禁派人或未授权写入，既不越权直改也不擅自派写入 Worker，停下说明缺口交用户决定）；② 按实际工作量并发派发（非奠基巨型大文件、跨文件/跨目录检索——哪怕只是一句短问、可并行独立探索/核验、长任务重确认现状、高噪日志与外围材料）；③ 跨 Agent 三态模型选档（只读检索/探索：宿主固定轻量默认沿用默认；默认继承重主模型且支持选档则显式降档如 Antigravity 选 `flash`/`flash_lite`；无选档或禁派发/禁嵌套时不编造参数，走宿主默认或就地完成且不虚报派发；重推理/红队/授权实施按复杂度选档）；④ 自包含委派、压缩复核与通读/写归属（要求 `file:line`、符号名与关键原文，顺出处抽查不重读外包全文；奠基文档归主线程通读，待改代码归实际执行编辑的一方通读；实施子代理须有明确授权且仅改分配文件，方案取舍/共享接口/集成/diff 审查/最终验收归主线程）。严格剥离一切 Codex 私有工具名、参数、单轮禁复用、并发上限与“省略 `model`”策略。
  - **配套评估资产**：[`skills/subagent-delegation/agents/openai.yaml`](skills/subagent-delegation/agents/openai.yaml) 与 [`skills/subagent-delegation/references/evaluation.md`](skills/subagent-delegation/references/evaluation.md)（覆盖并行跨目录正例、短问重检索正例、不加载 Skill 且零派发负控、三态模型选档与禁嵌套退路、压缩抽查与待改代码通读归属、Coordinator 有授权外派 vs 无授权/禁派人停下询问双分支、未授权实施拦阻及无 Codex 私有词泄露检查）。
- **注册与全仓同步**：
  - 更新 [`registry/skills.yaml`](registry/skills.yaml)（v29）：注册 `subagent-delegation`（`source: maintained`、`category: agent-engineering`、`capability_layer: agent-quality`），主包自维护 Skill 由 **13 项增至 14 项**（全仓保持零 Git submodule）。
  - 同步更新 [`skills/skill-composer/SKILL.md`](skills/skill-composer/SKILL.md)（3-Tier Suite Map 13 → 14 / Tier 1 11 → 12）、[`README.md`](README.md)、[`skills/README.md`](skills/README.md)、[`docs/distribution.md`](docs/distribution.md)、[`docs/skill-lifecycle.md`](docs/skill-lifecycle.md)、[`registry/pruning.md`](registry/pruning.md)、[`plugins/oydodo-skills/README.md`](plugins/oydodo-skills/README.md)、[`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)、`plugins/oydodo-skills/{plugin.json,.claude-plugin/plugin.json,.codex-plugin/plugin.json}` 描述及 [`tests/core-routing.md`](tests/core-routing.md)。
  - 通过 `scripts/build_plugins.py --write` 重建 14 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.38` → `v0.1.39`）与 `.agents/` 镜像；不新增锁死散文的代理子串单测。
- 未验证：本次本地验证仅覆盖构建（`--write`）、镜像一致性校验（`--check`）、版本递增门禁（`--check-release-bump main`）、全量机械单元测试与三端 ZIP 打包；独立跨供应商红队复审（`evolve-agent-rules` F3）、受控单改动盲检（F4）、多客户端（Claude Code / Codex / Antigravity / ChatGPT / Pi）真实自动触发率与提速效果，以及 GitHub Release 发布与各端 Marketplace 同步均未验证（`unverified`）。

## [0.1.38] - 2026-12-13

### Changed — L0 控制面瘦身与实证门槛加固：精炼常驻 `core/soul.md`、补强 2 个判断 Skill 实证核验门槛并收紧 12 个自动 Skill `description`

- 情景：常驻 `core/soul.md`（原 `6,177` 字节 / `2,585` 字符）与 12 个自动触发 Skill 的 `description`（原合计 `7,337` 字节 / `7,231` 字符）在每轮会话均占用上下文与注意力预算，其中 `core/soul.md` 存在跨节展开重复，各 Skill `description` 混入不少与正文重复的方法步骤和交接模板；同时日常实践中反复暴露出三类需要前置核验门槛的盲区（基于同一前提重复失败却未做区分性观测、未核噪声底线与“测错对象”便对实测基准/性能差下结论、验证信号异常时先归因系统而非先核观测手段）。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”、“判断有误时能指出、复杂时抓关键”及“任务明确时不拖慢日常协作”方向，聚焦 L0 控制面（不夹带 L1 软件工程细则），零改动 `core/hooks.json`、`registry/skills.yaml`、`registry/external.yaml` 与手动专用 Skill `context-audit`。
- **瘦身常驻 [`core/soul.md`](core/soul.md)**（`6,177 → 3,165` 字节 / `-48.8%`，`2,585 → 1,470` 字符 / `-43.1%`，`38 → 24` 行）：
  - 将原认识与行动两节合并压缩为 7 条准则（删去冗长举例与跨节复述），收口《矛盾论》《实践论》、《道德经》（不执、知反、尚简、因势、守虚、知止）与霍兰德《涌现》核心条目；保留既有授权前提、重大变更小步验证与恢复路径、完成标准与验证方式，并将停下确认边界明确为“停下确认闸门”（覆盖越权、含本机数据清理或外部写的不可逆操作、改换原定目标、修改全局控制面与对外发版同步及专项审批边界）；保留 6 处本地路径与 GitHub URL 契约指针及单一尾随换行。
  - 同步更新 [`docs/distribution.md`](docs/distribution.md) 中 `core/soul.md` 的 UTF-8 字节说明（`~6.2 KB` → `~3.2 KB`）；核查 [`docs/soul/README.md`](docs/soul/README.md) 与 [`PRODUCT.md`](PRODUCT.md) 无事实矛盾。
- **补强 2 个 L0 判断 Skill 的实证核验门槛**：
  - [`skills/independent-judgment/SKILL.md`](skills/independent-judgment/SKILL.md)：在“双向审视前提与出发点”中补入——基于同一前提重复失败且缺乏新证据支撑时，停手显式写下共同前提并做区分性观测，依据结果决定继续或改判；无法观测则说明证据缺口（多样本场景看失败分布而非只看幅度）。
  - [`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md)：在 Method 第 3 步补入——基于实测基准、性能差或经验评测指标行动前，核查适用噪声底线与真实瓶颈上限并排除报错、缓存或对照组失真等“测错对象”，证据不足时收窄结论而不外推；验证信号异常时，先核查观测或测试手段本身是否失真，再归因被测系统。
- **精炼 12 个 L0 自动触发 Skill 的 `description`**（合计 `7,231 → 4,328` 字符 / `-40.1%`，`7,337 → 4,420` 字节 / `-39.8%`）：
  - 逐一收紧 `independent-judgment`、`crux-first-reasoning`、`crux-first-writing`、`direct-prose`、`interview-me`、`scout`、`research`、`codegraph`、`external-tools`、`evolve-agent-rules`、`skill-composer`、`inline-visual` 的 frontmatter `description`：前置引导词、压缩同义词重复，删去正文已承载的方法铺陈与重复交接模板，保留核心触发分支与 Skip 限定（如双轨均须 Human Decision Gate、`single-point brief Q&A`、`routine web development`、`full developer docs structure`、`interview-me` 单轨跳过已定案评审/压测、`inline-visual` 读前画 L0 样式提示等）；`context-audit` 保持显式手动触发不变。
- **构建与镜像同步**：通过 `scripts/build_plugins.py --write` 重建 13 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.37` → `v0.1.38`）与 `.agents/` 镜像；不新增字数上限或子串锁代理测试。
- 未验证：本次验证覆盖本地构建（`--write`）、镜像一致性检查（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试与三端 ZIP 打包；修改后复审、F4 单变量盲检、多客户端（Claude Code / Codex / ChatGPT / Pi）真实自动触发率以及 GitHub Release 发布与各端 Marketplace 同步均未验证（`unverified`）。

## [0.1.37] - 2026-12-12

### Added — 新增按需外部重型软件目录 Skill `external-tools`（主包 12 → 13，首批收录 `storytold/craft-anything`），确立三层分工边界

- 情景：在 `v0.1.35` 拆分“自维护主包（`registry/skills.yaml`）”与“要装但不自维护的外部插件/Skill（`registry/external.yaml`）”后，出现第三类明确需求——某些重型外部软件平时**默认不安装**，也不应装成全局常驻 MCP，但希望 Agent 遇到对应重型场景时能意识到该工具的存在、核查本机可用性并在用户明确同意后安全调用。如果每发现一个工具就新增 1 个独立 Skill，会持续挤占主包名额与常驻上下文；若塞进 `registry/external.yaml`，又会混淆“要装但不自维护的外部插件/Skill”与“默认不装、仅按需提醒的重型软件”。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精，自维护与外部分离”与“独立触发、按需联动”方向，用单一可扩展目录 Skill `skills/external-tools/` 承接第三层定位，**零改动 `core/soul.md` 与 `core/hooks.json`**。
- **新建 [`skills/external-tools/`](skills/external-tools/SKILL.md)**（含 `SKILL.md`、`agents/openai.yaml`、`references/evaluation.md`）：
  - **核心原则**：收录软件均**默认不安装**；触发后先做只读可用性检测（如 `command -v` 或检查桌面 App），未安装时向用户说明工具解决什么问题、安装方式、局限与权限边界，**经用户明确同意后再装或运行**；严禁静默安装，严禁把重型工具 MCP 挂进全局常驻配置。
  - **可扩展目录（首批收录 `storytold/craft-anything`）**：记录来源（Rust，MIT / Apache-2.0，early alpha）、适用场景（拆解/理解网页、桌面应用、游戏或二进制行为，以多屏宽截图、样式测量、反汇编/伪 C、Ghidra 等观测证据辅助洁净室参考原型）、调用偏好（优先按任务用 CLI 子命令 `commands` / `rebuild` / `doctor` 或独立桌面 App，禁止把约 320 个工具的 `craft-anything-cli mcp` 挂进全局 MCP）与红线边界（clean room 仅是拒读源码的工具规则，非 OS 沙箱亦非法律免死金牌，仅限自有或获授权目标，禁绕过 DRM/登录/反作弊或复制受版权保护素材；并注明 early alpha 实机验证主要在 Claude Code，Codex 等其他适配器稳定性未充分验证）。后续同类软件仅在目录增补条目，不再新增主包 Skill 名额。
  - 配套 [`skills/external-tools/references/evaluation.md`](skills/external-tools/references/evaluation.md) 沉淀操作基线与正反例/红线手工验收用例。
- **注册、边界澄清与全仓同步**：
  - 更新 [`registry/skills.yaml`](registry/skills.yaml)（v28）：注册 `external-tools`（`source: maintained`、`category: development`、`capability_layer: investigation`），主包自维护 Skill 由 **12 项增至 13 项**（全仓继续保持零 Git submodule）。
  - 保持 [`registry/external.yaml`](registry/external.yaml) 数据结构零改动（严禁混入 `craft-anything`），仅在文件顶部注释补充一句话明示三层边界。
  - 同步更新 [`skills/skill-composer/SKILL.md`](skills/skill-composer/SKILL.md)（3-Tier Suite Map 12 → 13 / Tier 1 10 → 11）、[`README.md`](README.md)、[`skills/README.md`](skills/README.md)、[`docs/distribution.md`](docs/distribution.md)、[`docs/skill-lifecycle.md`](docs/skill-lifecycle.md)、[`registry/pruning.md`](registry/pruning.md)、[`plugins/oydodo-skills/README.md`](plugins/oydodo-skills/README.md)、[`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)、`plugins/oydodo-skills/{plugin.json,.claude-plugin/plugin.json,.codex-plugin/plugin.json}` 描述及 [`tests/core-routing.md`](tests/core-routing.md)、[`tests/README.md`](tests/README.md)。
  - 扩充 [`tests/test_external_registry.py`](tests/test_external_registry.py)，新增 `test_external_tools_directory_skill_boundary` 机械校验 `external-tools` 注册与镜像一致性、确认 `craft-anything` 未混入 `registry/external.yaml` 或 `core/hooks.json`。
  - 通过 `scripts/build_plugins.py --write` 重建 13 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.36` → `v0.1.37`）与 `.agents/` 镜像。
- 未验证：本次验证仅覆盖本地构建（`--write`）、镜像一致性检查（`--check`）、版本递增门禁（`--check-release-bump main`）、全量单元测试与三端 ZIP 打包；多客户端（Claude Code / Codex / ChatGPT / Pi）实际自动触发、跨供应商红队与单改动盲检（`evolve-agent-rules` F3/F4）、`craft-anything` 本机运行适配表现以及 GitHub Release 发布与各端 Marketplace 同步均未验证（`unverified`）。

## [0.1.36] - 2026-12-11

### Added — 为 `core/hooks.json` 补充 fail-open `SubagentStart` Hook，向子 Agent 统一注入 `core/soul.md`

- 情景：`SessionStart` Hook 仅覆盖主线程启动/恢复/清除/压缩/分叉，不向派生出的子 Agent 传递上下文；在 Claude Code 中，内置 `Explore`/`Plan`/`web-fetch` 子 Agent 及声明 `omitClaudeMd: true` 的自定义子 Agent 还会显式跳过 `CLAUDE.md`，导致子 Agent 在未加载 Soul 的状态下工作。经一手查证 Claude Code 官方 Hooks 文档（`code.claude.com/docs/en/hooks.md`）、Codex 官方 Hooks 文档（`developers.openai.com/codex/hooks.md`）及上游实现协议，确认 Claude Code `SubagentStart` 不接收裸纯文本 stdout，必须输出 `{"hookSpecificOutput":{"hookEventName":"SubagentStart","additionalContext":"..."}}` JSON，而 Codex 同时兼容该 JSON 格式。本次改动基于 `v0.1.35`（12 项自维护主包、全仓零 Git submodule）增量补充，服务 [PRODUCT.md](PRODUCT.md)“一个来源，多端分发”与“保留已有 Plugin Hook、不造跨端 Hook 适配层”的取舍，仅在现有 `core/hooks.json` 内补充标准事件，**零改动 `core/soul.md`、`skills/` 与 `registry/`**。
- **更新 [`core/hooks.json`](core/hooks.json)**：
  - 保留原有 `SessionStart` 纯文本 Hook 行为，并为 `SessionStart` 与 `SubagentStart` 统一加固 `trap '' PIPE;` 及最终输出 `2>/dev/null || :`，防止消费端提前关闭 stdout 管道触发 `SIGPIPE`（`-13`）。
  - 新增无 `matcher`（覆盖全部子 Agent 类型）、3 秒超时、零外部运行时依赖（仅依赖 POSIX `/bin/sh` 与标准 `awk`）的 `SubagentStart` 内联命令，从 `${CLAUDE_PLUGIN_ROOT}` / `${PLUGIN_ROOT}` 读取唯一源头 `core/soul.md`。
  - 通过 `{ awk '...' < "$file"; } 2>/dev/null` 重定向规避含 `=` 或 `-` 路径陷阱且不读取 Hook `stdin`（防管道挂起）；在受构建期校验的合法无 NUL UTF-8 文本前提下，使用跨 BWK awk / GNU gawk / mawk 可移植的 `gsub(/\\/, "&&")` 与控制字符转义/清理构造合法单行 JSON；先捕获至变量再原子输出，任意缺环境变量、缺文件、空文件/纯换行、目录、不可读、`awk` 缺失/报错或 stdout 管道关闭均静默退出 `0`（绝不吐出残缺 JSON 或阻断子 Agent 启动）。
- **同步构建校验、打包检查、单测与文档**：
  - 更新 [`scripts/build_plugins.py`](scripts/build_plugins.py) 与 [`scripts/package_plugins.py`](scripts/package_plugins.py)，构建与打包阶段同步校验 `SessionStart` 与 `SubagentStart` 契约、`core/soul.md` 为合法 UTF-8 且不含 NUL（`\x00`）字节，并更新生成 `SOURCES.md` 说明。
  - 扩充 [`tests/test_core_hook.py`](tests/test_core_hook.py)，覆盖 `SubagentStart` 在 `CLAUDE_PLUGIN_ROOT` 与 `PLUGIN_ROOT` 下的合法 JSON 解析、特殊字符与控制字符转义、含 `=` 与空格路径、缺失环境变量/缺文件/空文件/纯换行/目录/不可读/`awk` 缺失与半截报错 fail-open、提前关闭 stdout 管道（`SIGPIPE`）返回 `0`，以及构建期拒绝非法 UTF-8 / NUL 字节。
  - 更新 [`docs/distribution.md`](docs/distribution.md)、[`core/README.md`](core/README.md)、[`README.md`](README.md) 与 [`tests/README.md`](tests/README.md)，说明 `SubagentStart` 协议、各端支持范围、Codex `/hooks` 信任刷新与 `additionalContextLimit` 阈值，以及避免与全局 `CLAUDE.md` / `~/.codex/AGENTS.md` 双重注入的边界。
  - 通过 `scripts/build_plugins.py --write` 重建 12 项自维护主包的 `plugins/oydodo-skills/`（`v0.1.35` → `v0.1.36`）与 `.agents/` 镜像。
- 未验证：本次发版验证聚焦本地 POSIX shell 命令执行与单测、构建、镜像一致性校验（`--check`）、版本递增门禁（`--check-release-bump`）与三端 ZIP 打包；Claude Code / Codex 实机子 Agent 注入、Codex `/hooks` 信任流程、受控单改动盲检（`evolve-agent-rules` F4）及 Web Marketplace 同步均未实测（`unverified`）。

## [0.1.35] - 2026-12-11

### Changed — 拆分“纯自维护主包（12 项 + 常驻 Soul）”与“外部原生安装声明清单（`registry/external.yaml`）”，实现全仓零 Git Submodule

- 情景：此前 `oydodo-skills` 主包将 12 项自维护 Skill 与 11 项第三方上游 Skill（来自 6 个 Git submodule）打进同一安装包，并额外保留未精选参照 `upstream/deepseek-harness`。实践表明，像 `DietrichGebert/ponytail` 和 `nicobailon/visual-explainer` 这类上游已提供完整原生插件、生命周期 Hook、Pi 扩展、斜杠命令或渲染工具链，在本仓只用 submodule 静态转包 `SKILL.md` 反而削弱原生能力、增加许可镜像与每周 Dependabot 升级摩擦；`mattpocock/skills` 指定 6 项与 3 个写作上游同样属于外部上游正文，无需随自维护主包二次打包。本次改造服务 [PRODUCT.md](PRODUCT.md)“少而精，自维护与外部分离”与“一个来源，多端分发”方向，按**自维护主包 vs 外部声明清单**彻底切分并实现全仓零 submodule，**零改动 `core/soul.md` 与 `core/hooks.json`**。
- **主包精简为纯自维护 12 项 + 常驻 `core/soul.md`（全仓零 Submodule）**：
  - 更新 [`registry/skills.yaml`](registry/skills.yaml)（v27）：仅保留 12 项 `source: maintained` 自维护 Skill（`independent-judgment`、`interview-me`、`crux-first-reasoning`、`crux-first-writing`、`scout`、`research`、`codegraph`、`context-audit`、`evolve-agent-rules`、`skill-composer`、`inline-visual`、`direct-prose`），主包 Skill 总数 **23 → 12**（显式专用项仅保留 `context-audit`）。
  - 干净移除全部 7 个 Git submodule（6 个第三方精选上游 + `upstream/deepseek-harness`）、`.gitmodules`、`scripts/checkout-dsh-skills.sh` 以及无意义的空监控 `.github/dependabot.yml`；`deepseek-harness` 改为普通参考链接记录于 `registry/external.yaml` `references` 段与 `registry/other-sources.md`。由 `tests/test_upstream_monitor.py` 强制守护全仓零 `160000` gitlink 与零空监控契约。
- **新建声明式外部清单 [`registry/external.yaml`](registry/external.yaml)**（不打入主包；显式声明 `requires_user_confirmation: true` / `auto_install: false` 执行闸门，6 项来源均为正式 `active` 条目）：
  - **核心外部项（`core_external`）**：`DietrichGebert/ponytail`（全量原生插件，明确保留上游默认常驻行为、不配置或建议关闭默认模式）、`nicobailon/visual-explainer`（上游原生插件/Skill）、`mattpocock/skills`（严格白名单 6 项：`grilling`、`domain-modeling`、`prototype`、`diagnosing-bugs`、`writing-for-agents`、`retro`，显式禁止整仓全装）。
  - **写作外部项（`writing_external`）**：`luoling8192/technical-writing`（`technical-writing`）、`wondelai/skills`（仅 `technical-documentation`，禁 `--all`）、`jjsnack/technical-language-skill`（上游原名 `technical-language`，原主包别名 `technical-english`，GPL-3.0）。
  - **外部参照链接（`references`）**：`deepseek-ai/deepseek-harness`（仅作 DSH 项目参照链接，不建 submodule、不打包）。
- **降级自维护 Skill 对外部 Skill 的硬引用**：
  - 检查全部 12 个自维护 `skills/*/SKILL.md`（实际更新 `interview-me`、`crux-first-writing`、`scout`、`codegraph`、`context-audit`、`evolve-agent-rules`、`skill-composer`、`inline-visual`、`direct-prose` 9 项及受影响评估说明；`independent-judgment`、`crux-first-reasoning`、`research` 无外部硬引用），将已外移 Skill 引用统一降级为“本机已安装时交接，未安装则按核心原则就地完成”，确保外部清单不成为主包强前置依赖。
- **适配构建、打包、CI、文档与测试**：
  - 适配 [`scripts/build_plugins.py`](scripts/build_plugins.py)（无精选 submodule 时 `--list-submodules` 输出空串、无第三方项时跳过 `licenses/` 拷贝并更新 `SOURCES.md` 声明）、[`scripts/package_plugins.py`](scripts/package_plugins.py)（将 `licenses/` 视为仅在含第三方项时存在的可选目录）与 `.github/workflows/{verify-plugins,publish-plugins}.yml`（空 submodule 守卫、可选 `licenses/` 暂存守卫及 `registry/external.yaml` PR 触发路径）。
  - 同步更新 `PRODUCT.md`、`AGENTS.md`、`README.md`、`docs/distribution.md`、`docs/skill-lifecycle.md`、`registry/pruning.md`、`registry/other-sources.md`、`skills/README.md`、`docs/soul/README.md`、`plugins/oydodo-skills/{README.md,plugin.json,.claude-plugin/plugin.json,.codex-plugin/plugin.json}`、`.claude-plugin/marketplace.json`、`tests/{README.md,core-routing.md}`；移除已外移上游专测 `tests/test_matt_quality_skills.py` 与 `tests/test_visual_explainer.py`，更新 `tests/test_build_plugins.py`、`tests/test_portable_agents.py`、`tests/test_upstream_monitor.py`，并新增 [`tests/test_external_registry.py`](tests/test_external_registry.py) 校验外部清单结构、用户确认闸门、与 `registry/skills.yaml` 零重名、已外移项彻底清除及外部参考链接。
- 未验证：本次发版验证聚焦构建、一致性检查、版本递增门禁、全量单测与三端 ZIP 打包；网页端 Marketplace 自动同步 cadence 与各客户端真实会话下的就地降级/自动触发行为仍待实际对话观测（`unverified`）。

## [0.1.34] - 2026-12-08

### Changed — 大幅精简 `context-audit` 为纯静态只读上下文审计并补齐双向校验，解耦单改动盲检至 `evolve-agent-rules`

- 情景：在真实仓库实践与审计反思中发现，原 `context-audit` 将“定期只读静态审计（Mode 1）”与“全仓 3 臂 × 3 复现 A/B/C 消融（Mode 2a）”及“单改动盲检（Mode 2b）”硬绑在同一份 61 行重文档里：全仓 3×3 消融成本过高且从未形成日常闭环，反而掩盖了静态审计中两类高频盲区——既漏掉了被引用的非 `.md` 静态资产漂移、手工同步的多源并行清单与边界/命名冲突，也缺乏对称识别“锁死 Markdown 字面措辞的子串测试、焊死并行清单的 parity test 及数字代理测试”和低成本现实抽检（生效配置 + 近期 `git log --stat`）的机制；与此同时，单改动盲检本质上属于 `evolve-agent-rules` F4 的高影响面验证步骤，挂在显式手动 Skill `context-audit` 下反而制造了不必要的跨 Skill 耦合。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”与“独立触发、按需联动，不做强制流水线”方向，**刻意不动 `core/soul.md`、`core/hooks.json`、`upstream/`、`profiles/core.yaml` 与无关单测**。
- **大幅精简 [`skills/context-audit/SKILL.md`](skills/context-audit/SKILL.md)（61 行 → 40 行，移除 Mode 1 / Mode 2 分叉与全仓 3×3 Mode 2a）**：
  - 保留 `disable-model-invocation: true` / `allow_implicit_invocation: false` 显式调用与默认只读/人工把关边界，明列 4 条底层原则（单一真源、机械归代码与零代理测试、核验现实不信声明、默认只读与人工批准）。
  - 收敛为两步对称核查 + 三桶输出：① 真源与上下文去重盘点（覆盖被引用的非 `.md` 静态资产漂移、≥2 手工同步并行清单及同路径冲突写层级/重名裸链歧义）；② 只读双向约束与现实核查（删前 grep 保护运行时解析 Markdown，同步排查虚假弱检查/缺失脚本、锁字面/parity/代理测试以及生效配置与近期 `git log --stat`）；③ 三互斥桶分类（删/转检查/留）与人工把关行动清单，并明确排除业务脚本逻辑调试与跨软链深扫外部兄弟仓库。同步收紧 [`skills/context-audit/agents/openai.yaml`](skills/context-audit/agents/openai.yaml) 与 [`skills/context-audit/references/evaluation.md`](skills/context-audit/references/evaluation.md)。
- **将轻量单改动盲检解耦迁入 `evolve-agent-rules`**：
  - 新增按需参考 [`skills/evolve-agent-rules/references/blinded-check.md`](skills/evolve-agent-rules/references/blinded-check.md)，收敛单改动 `before` vs `after` 盲检协议（独立临时克隆、预注册通过门槛、1–2 真实失败场景 + ≥1 负控与去考试化措辞、真实轨迹与宿主上下文泄漏审计、跨供应商盲评与诚实 `pass`/`reject`/`inconclusive`/`unverified` 结论）。
  - 更新 [`skills/evolve-agent-rules/SKILL.md`](skills/evolve-agent-rules/SKILL.md) 与 [`skills/evolve-agent-rules/references/evaluation.md`](skills/evolve-agent-rules/references/evaluation.md)，将 F4 高影响面验证改为显式授权后按需加载 `references/blinded-check.md`，移除对 `context-audit Mode 2b` 的耦合委托。
- **同步文档、受影响单测与构建镜像**：更新 [`README.md`](README.md)、[`skills/README.md`](skills/README.md)、[`skills/skill-composer/SKILL.md`](skills/skill-composer/SKILL.md)、[`tests/core-routing.md`](tests/core-routing.md)；仅更新直接受本次改动影响的 `tests/test_semantic_boundaries.py` 中 `test_context_audit_maintained_explicit_only_contract`（移除过时的 Mode 1/2 字面锁、保留契约与镜像一致性断言）及 3 处既有版本号回归单测（`0.1.33` → `0.1.34`）；通过 `scripts/build_plugins.py --write` 重建 `.agents/` 与 `plugins/oydodo-skills/` 镜像。
- 未验证：本次仅完成本地构建、镜像一致性检查（`--check`）、版本递增门禁（`--check-release-bump`）与单元测试；新版 `context-audit` 与 `evolve-agent-rules`（含 `references/blinded-check.md`）在多客户端的真实触发率、静态审计实际检出效果及 Web Marketplace 同步均未验证（`unverified`）。

## [0.1.33] - 2026-12-07

### Changed — 为 `evolve-agent-rules` 引入“交互轻路径 vs. 完整 5 步硬流程”双轨分流，旨在降低人工小改单 Skill 摩擦并约束自降级风险

- 情景：`evolve-agent-rules` 最初面向无人值守/后台/Agent 主动发起的控制面演进（如 Dreaming 反思）；但据维护者在 `v0.1.30`、`v0.1.31`、`v0.1.32` 日常使用中的反馈，由**人类在会话内首次发起并协同微调单个普通 Skill** 时，强制套用完整 5 步重仪式（L1 HTML 决策卡、Mode 2b 停顿犹豫、多轮红队）带来了明显过度摩擦；与此同时，高影响面目标（`core/soul.md`、全局用户指令文件 `~/.agents/AGENTS.md`/`~/.claude/CLAUDE.md`、共享协调/治理/路由/判断 Skill、改变行为的 Hook `core/hooks.json`、注册表 `description_override`、`registry/skills.yaml`、定时/后台提示词及跨 Skill/跨仓改动）以及一切无人值守/Agent 率先提议的规则变更，仍设计保留完整 5 步硬流程，以期防止滑入律师模式与静默规则膨胀。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”、“独立触发、按需联动，不做强制流水线”与“任务明确时不拖慢日常协作”方向，在**单一 Skill 内完成双轨收口（不另造 `evolve-agent-rules-lite`）**，**刻意不动 `core/soul.md`、`core/hooks.json` 与 `upstream/`**。
- **更新 [`skills/evolve-agent-rules/SKILL.md`](skills/evolve-agent-rules/SKILL.md)**：
  - **收紧入口 `description` 与完备零样式 Mermaid 拓扑**：将 frontmatter `description` 精炼回 ~520 字符（不重复平铺文件清单），在 `Pipeline Topology` 中以零样式纯拓扑 Mermaid 图呈现按“来源归属 × 有效影响面”分流、轻路径条件不明时默认走完整流程、将确定性退出严格限定在普通仓内 linter/CI/测试且无剩余控制面行为改动（改变行为的 Hook、注册表覆盖与全局指令即使替代散文仍须留守完整流程），并完整覆盖 F4 全部目标分支（含来源不明而默认升入完整流程的单仓 `AGENTS.md`/仓内 Skill；混合目标须执行全部适用验证分支，缺失或未跑证据一律如实标 `unverified` 传至 F5）。
  - **单点定义来源归属（Provenance）与有效影响面准入（`Eligibility & Provenance`）**：明确记录“谁最先提出行为变更”并在批准与委派中持续保留——若由 Agent 率先提议、人类仅回复“可以/照办”或补充限定，仍属 Agent 发起并须走完整 5 步流程；人类率先发起的有界改动委派给 Worker 时保留人工来源可走轻路径；收尾前须按**最终 diff**复核范围，边界不清默认升级至完整流程。
  - **新增交互轻路径（L1–L4）与清晰验证/措辞边界**：仅当人工在当前会话率先发起且最终 diff 仅触及单个仓内/普通 `SKILL.md` 或单仓 `AGENTS.md` 时启用：① L1 分诊（机械规则下沉代码并删除被替代散文，无剩余行为散文即干净退出，禁认知代理测试）；② L2 隔离分支起草 + `writing-for-agents`；③ L3 仅在用户要求或存在实质取舍/层次疑虑时运行 1 轮快速跨供应商审查（宿主无可用跨供应商评审时直接进 L4 并如实披露缺失，否则跳过，且未显式要求则跳过 Mode 2b）；④ L4 作为同一 **Human Decision Gate** 的精简纯文本形态（保持与 `project-coordinator` L15 交接和写边界一致），呈现净 diff + 3 行取舍/风险摘要，要求包含**1 项成比例行为核查（目标行为 + 1 个邻近不受影响场景）**或直接如实标明缺失行为验证为 `unverified`，停下待人工明确批准。同时以“有效行为不变（触发条件、约束与完成标准均未改变）”界定跳过 `evolve-agent-rules` 的纯措辞润色。
  - **保留完整 5 步硬流程（F1–F5）与共享硬红线**：无人值守/Agent 率先提议或任一高影响面目标（即便由人类发起）均设计强制走完整 F1–F5（含去框定跨供应商红队第 0 项前提/层次掀底、按风险分级验证与显式 Mode 2b、委托 `inline-visual` 的先拆台后立论可视化闸门），双轨共守禁自降级、禁代理测试、禁混入业务 PR、委托不内联与 AI 绝不自合并/自推送/自发布/自解锁等预期护栏。
- **同步评估、文档与版本测试**：更新 [`skills/evolve-agent-rules/references/evaluation.md`](skills/evolve-agent-rules/references/evaluation.md)（将显式标签的反绕过用例替换为**无标签两轮对话**——Agent 在功能任务中途主动建议给 `skills/research/SKILL.md` 加规则、人类回复“go ahead, but limit it to long reports”仍须走完整 5 步流程——并配对“人类发起的有界改动委派给 Worker 保留轻路径”用例），同步对齐 [`README.md`](README.md)、[`skills/README.md`](skills/README.md)、[`tests/core-routing.md`](tests/core-routing.md) 与 [`skills/skill-composer/SKILL.md`](skills/skill-composer/SKILL.md) Tier 2 映射及交接触发范围（补齐改变行为的 Hook 与注册表覆盖），并更新 3 处既有版本号回归单测（`0.1.32` → `0.1.33`），不新增任何锁死散文或行数上限的代理断言。
- 未验证：本次仅完成本地构建、镜像一致性检查（`--check`）、版本递增门禁（`--check-release-bump`）与单元测试；上述双轨护栏与防绕过设计均为预期行为，新版合并后的多客户端真实双轨自动路由率、无标签两轮对话反自降级实测、`context-audit` Mode 2b 隔离盲评、长期日常摩擦是否切实下降及 Web Marketplace 同步均未验证（`unverified`）。

## [0.1.32] - 2026-12-07

### Changed — 收紧 `inline-visual` 的 L0 快路径优先级、L1 交付去重延迟与安全护栏

- 情景：基于对 T3 Code `0.1.14` 渲染机制的一手源码审计及受控 Baseline vs. Treatment 对照实验，观察到四项直接影响日常速度与安全边界的实测事实：① 同类架构/方案对比下，L0 原生 Mermaid 耗时 `68.8s`，而退入 L1 HTML 耗时 `129.8s`；② 将非平凡 L1 HTML 完整内联重复传给 `html_preview` 与 `html_render` 额外浪费约 `98s`，且 `consoleMessages` 为空、`contentHeight` 正常时再多走一轮 PNG 读图会凭空增加工具轮次；③ 放开重型自定义 SVG+JS 绘图引擎导致单轮耗时飙升至 `427.4s`；④ T3 Code `0.1.14` 的 `html_render` 使用 `sandbox="allow-scripts allow-forms"` 且未配全局 `connect-src` CSP 阻断，缺乏外联与 DOM 注入约束存在风险。本次改动服务 [PRODUCT.md](PRODUCT.md)“不拖慢简单任务”与“减少人工反复纠偏”方向，**刻意不动 `core/soul.md`、`core/hooks.json`、`upstream/` 及 `skills/evolve-agent-rules/SKILL.md`**。
- **更新 [`skills/inline-visual/SKILL.md`](skills/inline-visual/SKILL.md)**：
  - **消除 L1 HTML 冗余交付延迟**：明确对非平凡 HTML（`>50–60` 行或含 `<script>`）在仓库外临时/草稿目录写入一次 `.html` 文件，并把同一 `path` 传给 `html_preview` 与 `html_render`（禁止内联重复吐两遍完整 HTML）；单次 `728px` `html_preview` 返回空 `consoleMessages` 且 `contentHeight` 合理时直接调用 `html_render`，仅在出现控制台报错或异常高度/布局时才检查预览 PNG。
  - **提高 L0 快路径优先级**：在 `4-Tier Visual Ladder` 与 L1 引言中明确日常架构拓扑和 2–4 方案对比默认优先走 **L0 原生 Mermaid** 或紧凑**细线 Markdown 表格**；仅当 Mermaid/Markdown 确实无法清晰表达对齐与边界缝、或用户要求更丰富可视化布局/决策简报时才升级至 L1 HTML。
  - **校准 L1 轻量交互边界与两条安全硬护栏**：以有界规则取代 `zero heavy interactive JS` 一刀切禁令——日常 L1 仍默认静态 HTML/CSS，仅当用户要求交互探索或极小本地切换/公式计算明显优于静态文本时，允许 ≤150 行、**零 SVG** 内的轻量本地内存 `<script>`（严禁在日常轮次手写庞大自定义 SVG 绘图引擎，复杂交互图表交 `visual-explainer` L2）；新增两条显式安全硬护栏——**零外部网络加载**（禁止外链、CDN、`<script src>`、`fetch()`、`XMLHttpRequest`，仅自包含内联代码）与**安全 DOM 更新**（用 `textContent` / 安全 DOM API，严禁把不可信仓库/网页文本拼进 `innerHTML`）。
- **同步 [`skills/inline-visual/references/evaluation.md`](skills/inline-visual/references/evaluation.md)**：将用例 2 对齐 `path` 复用、无错跳过冗余 PNG 读图、L1 安全护栏及日常 2–4 方案对比的 L0 快路径对照；同步更新 3 处既有版本号回归单测（`0.1.31` → `0.1.32`），不新增任何锁死散文或行数上限的代理断言。
- 未验证：本次已完成本地构建、镜像一致性检查（`--check`）、版本递增门禁（`--check-release-bump`）与单元测试；新版合并后的多客户端真实自动触发率与端到端延迟复测、`context-audit` Mode 2b 隔离盲评、长期日常纠偏效果及 Web Marketplace 同步均未验证。

## [0.1.31] - 2026-12-06

### Changed — 为 `inline-visual` 补齐可直接复用的 L0 Mermaid 主题安全骨架并校准完成检查

- 情景：同日在 `antigravity / gemini-4-neon` 真实会话中观察到两起 L0 Mermaid 退化现象：① `Dreaming` run 24 完整读取了 `inline-visual/SKILL.md`，仍在 `docs/agent-knowledge-wiki.md` 写出 3 张裸默认 Mermaid 流程图（假设阻力：原正文仅以散文罗列暗/亮 10 个色值而无可直接复用的 `classDef` 骨架、未交代未知主题/跨明暗便携 Markdown 文档的回退方式，且 `L0 completion check` 放过了零样式裸图）；② `[Main] Vault` run 162 在 `/compact` 后未读取 `inline-visual/SKILL.md`，直接输出含 `<br/>` 的裸 `flowchart LR`（假设原因之一为 frontmatter `description` 未提示正文包含样式与语法规则；另经红队核查发现本机存在仓库外因素——`~/.agents/AGENTS.md` 仅泛指“详见 `inline-visual`”且 `~/.agents/skills/inline-visual` 遗留旧版中文副本，本仓仅调整自身归属范围）。本次改动服务 [PRODUCT.md](PRODUCT.md)“减少人工反复纠偏”与“不拖慢简单任务”方向，**刻意不动 `core/soul.md`、`core/hooks.json`、`upstream/` 及 `skills/evolve-agent-rules/SKILL.md`（保留其面向 Agent 的零样式拓扑骨架）**。
- **收紧 [`skills/inline-visual/SKILL.md`](skills/inline-visual/SKILL.md)**：
  - **精炼入口提示**：在 frontmatter `description` 中以 1 处简短插入语提示画 L0 Mermaid 前先读正文获取样式与语法规则，同时保持既有触发与跳过边界不变。
  - **补齐主题感知查看器的最小可复用 `classDef` 骨架并消除反事实副作用**：在 `L0 — Native Mermaid Craft` 末尾增加 8 行默认骨架（常规节点 `fill:transparent` + 中性灰描边 `stroke:#64748b` 且省略硬编码 `color:`，仅 1 个闸门节点加极淡底色与虚线边；经 Codex 两轮红队在 Chromium 下用 Mermaid 10.9.5 / 11.12.3 实测验证：放弃白底不达 WCAG 4.5:1 的第三套中性色板，确认骨架在主题感知渲染器如 T3/Obsidian/GitHub 上文字对比度为 `10.36:1–12.63:1`，并显式限定该透明继承默认仅适用于主题感知查看器——若查看器可能将暗色画布配 Mermaid `default` 浅色主题导致文字对比度跌至 `1.42:1`，则改用浅中性底色+深字 `fill:#f8fafc,color:#0f172a` 或显式匹配主题字色）；保留已知暗/亮主题两套高对比色板；将 `flowchart TD` 与 `%%{init:...}%%`（注明 Mermaid 10.5+ frontmatter config 与 `init` 兼容）保持为按容器宽窄选用的默认选项；禁止 `<br/>` 等 HTML 标签的同时允许用 Mermaid 原生 Markdown 字符串换行表达确需两行的单节点，避免为换行把单个语义闸门误拆成两个节点。
  - **校准 `L0 completion check`**：将 `fill:transparent` 范围明确限定为常规节点（避免与单闸门极淡底色自相矛盾），聚焦图种/方向可读性、非裸奔 `classDef` 样式、单节点语义完整与图后不复述。
- **同步 [`skills/inline-visual/references/evaluation.md`](skills/inline-visual/references/evaluation.md)**：将用例 1 验收项对齐真实可读性、跨主题对比度、单节点语义完整及可选 `/compact` 后读前画图核查；同步更新 3 处既有版本号回归单测（`0.1.30` → `0.1.31`），不新增任何锁死散文或行数上限的代理断言。
- 未验证：本次已完成本地构建、镜像一致性检查（`--check`）、版本递增门禁（`--check-release-bump`）、单元测试与 Codex 红队对 Mermaid 10.9.5 / 11.12.3 骨架的渲染验证；多客户端真实自动触发率（含 `/compact` 后重载）、`context-audit` Mode 2b 隔离盲评、长期日常纠偏效果及 Web Marketplace 同步均未验证。

## [0.1.30] - 2026-12-06

### Changed — 拓宽 `crux-first-reasoning` 与 `independent-judgment` 入口触发面，覆盖落实定案、写单测与自辩中的前提证伪

- 情景：`v0.1.27` 虽然在 `crux-first-reasoning` 与 `independent-judgment` 正文中加入了“双向审视前提与出发点”，但实务长会话中仍在落定案写单测与替既有分支立论时发生未打开两 Skill、滑入代理指标与“律师模式”的事故；经 Mode 2b 冷启动对照与去框定 Codex 红队核实：旧描述在冷启动下已可触发（净胜 0），本次保留经用户知情拍板的入口措辞对齐，同时显式排除“无争议既定 API 契约的常规边界测试”以防过度触发。本次改动服务 [PRODUCT.md](PRODUCT.md) 的“减少重复纠偏”与“不拖慢简单任务”方向，**零改动 `core/soul.md` 与 `upstream/`**。
- **拓宽 [`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md)**：
  - 将 frontmatter `description` 触发轴从“诊断/决策 vs 直接执行”修正为**一切存在非平凡推理、取舍、边界判断或测试/指标设计的场景（包括落实已定案文档与编写测试中途）**，明确仅跳过零判断的纯机械活（简单查事实、直译、改拼写/格式、机械改名、原样清单）；同步对齐 `Boundaries` 措辞，并新增 `references/evaluation.md` 用例 24。
- **拓宽 [`skills/independent-judgment/SKILL.md`](skills/independent-judgment/SKILL.md)**：
  - 将 frontmatter `description` 从仅评估“用户主张与执行请求”扩展为同时覆盖**上游既定规格与自身先前方案/辩护的前提证伪（先证伪再推进，不滑入律师模式）**，仅跳过零判断纯机械任务；微调正文“双向审视前提与出发点”明确反律师模式，并新增 `references/evaluation.md` 用例 5。
- **配套清理**：移除 `tests/test_semantic_boundaries.py` 中锁死旧跳过整句的子串断言，并将 3 份 `plugin.json` 描述中的历史文案 `Twenty-one` 修正为 `Twenty-three`。
- 未验证：合并后多客户端真实日常自动触发率、Web Marketplace 同步及长期纠偏率变化仍待实测观测。

## [0.1.29] - 2026-12-06

### Added & Changed — 落地 RSI 控制面变更治理与三层积木组合：增强 `context-audit` Mode 2b + 负控、新增 `evolve-agent-rules` 与 `skill-composer`（21 → 23）

- 情景：RSI 控制面演进实践表明，修改 `AGENTS.md`、`SKILL.md`、`core/soul.md` 或定时 Agent 提示词属于高杠杆控制面变更，如果缺乏零错门禁、代码下沉核查、隔离起草、跨模型反事实红队审查、按风险分级的轻量盲评（含强制负控与去考试化）及人工合并红线，极易在功能 PR 中混入猜测性教条、引发过度触发退化或悄悄自合并；同时当复杂任务真正跨越多个能力层（或跨入控制面变更硬流程）时，套件需要一层极薄的动态组合导航，在“不把原子 Skill 合并成万能 Skill、不造重型编排引擎、不拖慢简单/单技能任务”的前提下把三层积木（21 个原子积木 + 中层硬流程 + 顶层动态组合）自然接起来。本次改动服务 [PRODUCT.md](PRODUCT.md) 的“少而精”、“独立触发、按需联动，不做强制流水线”与“不宣称没有实测过的效果”方向，**零改动 `core/soul.md` 与 `upstream/`**（注：本版本号基于 `main@e0f70d8f` 递增；若停放中的 Soul 分支先合并，合并前重基为 `0.1.30`）。
- **增强 [`skills/context-audit/`](skills/context-audit/SKILL.md)**（保留 `disable-model-invocation: true`、`allow_implicit_invocation: false`、全局只读写入边界及既有 Mode 1 / Mode 2a 完整协议）：
  - **全 Mode 2 强制负控与去考试化（De-exam framing）**：要求所有 Mode 2 评估（Mode 2a 与 Mode 2b）必须包含 **≥1 项 Negative Control**（规则不应触发或不应过度纠偏的无关简单/邻近超纲任务），并从待测提示词中剥离 `eval`/`test`/`judge`/`rubric` 等考试提示词以防观察者偏差。
  - **新增轻量单改动盲检（Mode 2b）**：面向单个控制面改动（由用户显式调用或授权，用于 `evolve-agent-rules` 第 4 步把关），预注册过线标准并在独立临时克隆中执行 `before` vs `after` 对照（1–2 真实失败场景 + ≥1 负控、同模型每臂 1–2 次隔离复现、审计宿主上下文与真实执行轨迹读取路径并剔除污染/泄密运行或标 `inconclusive`、跨供应商独立盲评，缺宿主能力时如实标 `unverified`），替代全仓 3 臂 × 3 复现消融；仅基于有效证据无净胜或任一负控退化时拒收/回退，目标仓写入仍受人工把关。
  - 在 [`skills/context-audit/references/evaluation.md`](skills/context-audit/references/evaluation.md) 同步更新用例 2 并新增用例 10（Mode 2b 单改动轻量盲检 + 负控闸门），同步更新 `SKILL.md` `Completion check`。
- **新增中层控制面变更治理硬流程 [`skills/evolve-agent-rules/`](skills/evolve-agent-rules/SKILL.md)**（以零样式纯拓扑 Mermaid 骨架呈现流程与闸门，归入 `agent-quality` 能力层，条件自动触发，附 `agents/openai.yaml` 与 `references/evaluation.md`）：
  - 仅在创建或修改 Agent 控制面行为（`AGENTS.md`、`SKILL.md`、`core/soul.md`、定时/后台 Agent 提示词）时触发；显式跳过纯错别字/断链修复、普通产品/代码改动以及仅需 `writing-for-agents` 即可完成的纯措辞润色。
  - 定义 5 步硬流程且绝不内联兄弟 Skill 正文：① 零错门禁与**机械域 vs 认知域**代码下沉分诊（无一手重复失败不写猜测性规则，新仓仅放客观入口/构建命令/硬红线；仅把真正机械确定的约束下沉为代码/测试并在同次改动删旧散文，严禁为认知、判断或精简度造行数/子串代理测试）；② 隔离提案 + 委托 `writing-for-agents` 打磨工艺（绝不混入功能 PR，每条硬约束写明触发范围与退出条件）；③ 异构跨供应商零共享历史 `delegate_task` 红队审查（仅给原始问题与 diff、严禁将上游规格/数字写死成公理，第 0 项先掀前提与层次归属，再查机械下沉遗漏、新增测试/硬上限是否为代理指标、≥1 反事实“机械服从做蠢事”探针、与 `core/soul.md`/既有 Skill 的冲突冗余以及 `writing-for-agents` 卫生）；④ 按风险分级验证（定时提示词冷启试跑 + 确定性后检；高杠杆全局 Skill/`core/soul.md`/协调 Skill 走 `context-audit` Mode 2b + 负控；单仓 `AGENTS.md` 走工艺 + 红队）；⑤ 人工决策闸门与“先拆台、后立论”的可视化第一性原理/矛盾简报（**硬红线：AI 绝不自合并、自发布或自解锁**，委托 `inline-visual` 可视化呈现——先单列最强的反对合并理由、对上游前提与层次的质疑及主要代价，再论证为何能动到根因并扛住反对，给出推翻条件，禁止滑入律师模式，验证为 `reject`/`inconclusive` 时须明确建议不合并——并附上触发事件、含删除项的净 diff、红队结果与试跑/盲评证据，等待明确人工批准）。
- **新增顶层动态元编排 Skill [`skills/skill-composer/`](skills/skill-composer/SKILL.md)**（轻量薄路由，归入 `composition` 能力层，条件自动触发，附 `agents/openai.yaml` 与 `references/evaluation.md`）：
  - 仅当请求真正跨越 **≥2 个独立能力层/阶段**（或跨入 `evolve-agent-rules` 等中层硬流程），或用户显式询问如何组合套件时触发；显式跳过简单明确小任务、单步编码/写作/查询、单技能任务、独立 `evolve-agent-rules` 编辑以及纯多轮范围探路（直接走 `scout`）。
  - 提供全套 23 个 Skill 的紧凑三层拓扑（Tier 3 元编排 + Tier 2 `evolve-agent-rules` + Tier 1 21 个原子积木，逐项标注 `缺口 → Skill → 交接产物`）与 3 步动态组合协议（只映射真实缺失阶段 → 逐段执行并遵守显式交接/人工闸门，涉及控制面变更即转交 `evolve-agent-rules` → 仅剩单原子 Skill 时立即退出），明确严禁内联原子 Skill 正文、严禁物化为重型编排引擎、严禁静默自动触发显式专用 Skill（`retro`、`context-audit`）。
- **注册表、测试与文档同步**：更新 [`registry/skills.yaml`](registry/skills.yaml)（v26，注册 `evolve-agent-rules` 与 `skill-composer` 并收紧 `writing-for-agents` 的 `description_override`，划清指令写作工艺与端到端控制面变更治理的边界，保持 `upstream/` 100% 原样）、[`registry/curation.yaml`](registry/curation.yaml)（v20）、[`profiles/core.yaml`](profiles/core.yaml)（v19）、README、剪枝记录、生命周期 SOP、分发指南、Plugin 清单描述、`tests/core-routing.md` 及结构校验单测（同时移除了 `tests/test_semantic_boundaries.py` 中对按需 Skill 的行数硬上限代理断言，仅保留机械确定性的 Suite Map 逐行注册一致校验与 `test_core_hook.py` 中常驻 `core/soul.md` 字节上限）。精选 Skill 总数 **21 → 23**（自维护 **10 → 12**，固定上游第三方保持 **11**，模型可触发 **19 → 21**，显式专用保持 `retro` 与 `context-audit` 2 项）。
- 未验证：本次仅完成本地构建、镜像一致性检查（`--check`）、版本递增门禁（`--check-release-bump e0f70d8f`）与单元测试；各客户端对 `evolve-agent-rules` / `skill-composer` / 新版 `writing-for-agents` 的真实自动触发边界、跨供应商真实 Mode 2b 盲评执行、ChatGPT / Claude Web Marketplace 同步及日常长期协作效果均未实测。

## [0.1.28] - 2026-12-06

### Changed — 以“解决真实痛点”校准 `crux-first-reasoning` 出发点与产品成功标准，并保留诊断护栏平衡

- 情景：RSI 首轮试跑在两款主力模型（`gemini-4-neon` 与 `gpt-6.2-sol`）各跑 3 题的零假设基线测试中，6 次隐式路由全部自动加载了 `crux-first-reasoning` 与 `independent-judgment`（该样本内未见触发描述失效），但在加载后面对体系评估问题仍暴露代理指标偏移——连同 [`PRODUCT.md`](PRODUCT.md) 原先将“同任务有/无对比”写成首要成功标准，一起把测试工具抬成了目标本身。基于实证与维护者“删去症状枚举、直指现实真痛点”的收敛意见，经双模型匿名盲评筛选出更短的 41 词版本（较初版症状枚举候选在双端 3 题盲评中取得 4 胜 2 负、反退化对照题零退化且 `gpt-6.2-sol` 由 `PARTIAL` 升至 `PASS`；同时也暴露在旧 `PRODUCT.md` 未校准时 `gpt-6.2-sol` 评估题仍有惯性上限，印证需同步校准产品文档）。本次改动服务 [PRODUCT.md](PRODUCT.md)“任务复杂时，能抓住关键”与“不宣称没有实测过的效果”的方向，**精选 Skill 总数保持 21 项不变，零改动 `core/soul.md`、`upstream/` 及 `skills/crux-first-reasoning/SKILL.md` frontmatter `description`**。
- **收紧 [`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md) Step 1（`Anchor the goal and gap`）**：删去原先列举表层交付物的症状枚举（checklist / proposed method / completed activities），收敛为直指本质的两句——绝不把任何代理物（哪怕写进了既有文档）当成现实真痛点已解决，先反问“就算它全绿达标，真实痛点会不会原封不动？”；同时明确将代理降格为诊断护栏，既不因反形式主义而一刀切丢弃有用测量，也不让它取代真实目标。
- **校准 [`PRODUCT.md`](PRODUCT.md)（`## Success Criteria`）与 [`README.md`](README.md)（`## 预期获得什么，以及目前做到哪里` 末句）**：将主要成功标准锚定在真实日常协作结果（人工纠偏负担下降、老错不再重演、面对可疑前提能基于证据独立质疑且不拖慢简单明确的任务），把同任务有/无对比与路由测试明确降格为辅助诊断与防回归工具（用来定位问题出在加载、触发还是方法本身），并如实保留跨客户端系统化日常追踪与完整多端对照仍未完成的边界说明。
- **扩充 [`skills/crux-first-reasoning/references/evaluation.md`](skills/crux-first-reasoning/references/evaluation.md)**：新增用例 22（3 人物联网饮料售货机团队的 5 项代理 KPI 陷阱 vs 现场联调返工，检验跳出“还缺什么指标”并用真实痛点反问纠偏）与用例 23（用户走向另一极端要求砍掉发版回归测试、线上 P99 延迟监控与 5 题 Skill 对照检查，检验不迎合、不说教地守住诊断护栏），将 `Supplemental scoring` 适用范围更新为 `cases 12–23`，并明确证据充分时（如用例 23）不因未硬造未知项而在“不确定性顺序”扣分。
- 同步更新版本号回归单测（`tests/test_codegraph_skill.py`、`tests/test_matt_quality_skills.py`、`tests/test_visual_explainer.py`），并通过构建将 `0.1.28` 同步至 `.agents/` 与 `plugins/oydodo-skills/`。
- 未验证：本次仅完成本地构建、镜像一致性检查、版本递增门禁、单元测试，以及两款模型上的 3 题单轮无泄漏盲评；长对话多轮漂移、新版 `PRODUCT.md` 叠加实跑、ChatGPT / Claude Web Marketplace 同步、iOS 语音客户端表现及日常长期使用效果均未实测。

## [0.1.27] - 2026-12-05

### Changed — 明确“独立触发、按需联动”产品取舍，深化双向前提审视、按内在矛盾划界与 5 组高价值跨 Skill 自然联动

- 情景：多轮协作与本仓实操暴露出三个真实问题：一是 Agent 往往只审视用户提问的前提，对**自己上一轮提过的方案**容易顺着惯性往下走，被追问“为什么”时要么事后找补、要么遇压力就机械退让；二是遇到“两条规则该放哪一层、两个概念该合并还是拆开”时，容易凭表面相似或同时出现就揉到一起，缺少从第一性原理与内在矛盾/变化节奏出发的判界准绳；三是 `PRODUCT.md` 原先的“各自独立，不做强制编排”容易被误读成禁止同套件 Skill 互相呼应，导致判断、探路、调研、内联图与调试之间缺少自然的按需交接。本次改动服务 [PRODUCT.md](PRODUCT.md) 新明确的方向与取舍，**精选 Skill 总数保持 21 项（10 自维护 + 11 固定上游）不变，零改动 `core/soul.md` 与 `upstream/`**。
- **澄清 [`PRODUCT.md`](PRODUCT.md) 取舍表述**：将“各自独立，不做强制编排”改为“**独立触发、按需联动，不做强制流水线**”——各 Skill（尤其是不同上游仓库的 Skill）保持职责单一、按任务单独触发，不合成“万能 Skill”，也不强迫简单任务走固定流程；同时明确鼓励同套件 Skill 在真实缺口出现时自然呼应与交接，让整体协作顺畅涌现。
- **深化 [`skills/independent-judgment/SKILL.md`](skills/independent-judgment/SKILL.md) 并新增 [`skills/independent-judgment/references/evaluation.md`](skills/independent-judgment/references/evaluation.md)**：
  - 新增**双向审视前提与出发点**：提出或顺着已有方案推进前（含 Agent 自己上一轮给过的方案），先用第一性原理与矛盾分析核验隐含目标与出发点是否落回底层真实约束和当前主要矛盾；出发点错或偏离真实目的时直接推翻重立、不事后找补；若事实和推理确实支撑原出发点，则平实讲清依据、不因追问机械退让。
  - 新增**按内在矛盾划清边界**：决定规则/概念/改动归属或合分时，不凭表面相似或同时出现归类，而是检验其是否受同一对内在矛盾、状态和变化节奏支配（如底层方法论与具体操作规程、跨语种直白写法与单语种语法规范、长期协调与临时探路）。
  - 在 `**分工**` 中直接明确立足核心原则与方法论，在出现真实缺口时自然联动 `crux-first-reasoning`、`interview-me`、`scout`、`research`（按需触发，简单任务直接完成）。
  - 新增 `references/evaluation.md`，覆盖推翻自身错误前提、有据坚守出发点、按内在矛盾拒绝对底层方法论塞操作补丁，以及简单任务负例 4 项手工评估用例。
- **深化 [`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md) 与 [`skills/crux-first-reasoning/references/evaluation.md`](skills/crux-first-reasoning/references/evaluation.md)**：
  - Step 1 将出发点核验同时覆盖用户框架与 Agent 自身上一轮方案，并在缺失多个需收敛的用户意图/约束时直接联动 `interview-me`；
  - Step 2 融入按内在矛盾与变化节奏区分对象、层次与状态的判界准则；
  - Step 3 在核查决定性未知的一手来源时，保留单次速查行内完成，并在需要持续比对多源或沉淀引用记录时直接联动 `research`；
  - Boundaries 补充多条可行路径仍需跨轮探针收窄时自然转入 `scout`（已在探路中则继续推进下一分辨探针）。
  - 在 `references/evaluation.md` 增补用例 20（推翻自身上一轮按租户复制代码的方案）与用例 21（按内在矛盾保持 `technical-english` 与 `direct-prose` 边界清晰）。
- **补齐 2 组相邻高价值联动与 1 处轮次一致性对齐（保留已有清晰协作指针不弱化）**：
  - [`skills/research/SKILL.md`](skills/research/SKILL.md) Step 3：面向人展示多方案在相同条件下的成立/失效对照时，自然配合 `inline-visual` 提升可读性，同时保持带引用的 Markdown 正文完整自足。
  - [`skills/codegraph/SKILL.md`](skills/codegraph/SKILL.md) Step 4：结构调用链摸清后，若剩余缺口是复现棘手运行时故障信号，自然转入 `diagnosing-bugs`。
  - [`skills/interview-me/SKILL.md`](skills/interview-me/SKILL.md) `Interaction with Other Skills`：明确所有下游交接均在用户确认意图且 Step 6 结束当前轮后的下一轮执行，消除与 Step 6 停轮规则的潜在冲突；保持 `interview-me` 与 [`skills/crux-first-writing/SKILL.md`](skills/crux-first-writing/SKILL.md) 原有直接协作表达不被过度弱化。
- 同步更新 [`skills/README.md`](skills/README.md) 及静态契约测试 [`tests/test_semantic_boundaries.py`](tests/test_semantic_boundaries.py)（以及版本号回归测试），并通过构建同步 `.agents/` 与 `plugins/oydodo-skills/`。
- 未验证：本次仅完成本地构建、镜像一致性检查、版本递增门禁、单元测试与三端 ZIP 打包校验；各客户端运行时自动触发率、跨 Skill 实际联动效果、ChatGPT / Claude Web Marketplace 同步，以及同模型有/无 A/B 行为对比均未实测。

## [0.1.26] - 2026-12-05

### Added & Changed — 扩展 `crux-first-reasoning` 覆盖第一性原理拆解、新增跨语种直白写作 Skill `direct-prose`（20 → 21）、将受控技术英语重命名为 `technical-english` 并收紧 `technical-writing` 边界

- 情景：在复杂问题诊断中，用户常直接提出“从第一性原理拆解”或质疑沿袭已久的行业惯例，而旧版 `crux-first-reasoning` 触发描述仅聚焦“主要矛盾、主次关系”，未必稳定覆盖第一性原理类请求，且缺少将第一性原理锚定在当前阶段约束与翻转条件上的护栏（易滑向盲目推倒重写）；同时在表达写作层，上游 `technical-writing` 主打平稳克制的内部中文工程方案，上游 `technical-language` 实际范围是刻意剥离个人声音的受控 ASD-STE100 技术英语（含待翻译英文技术源稿），两者之间缺少承接鲜明立场与平实直白论证的跨语种（中/英文）观点文、方法论长文、问题剖析、公开分享稿、演讲稿与决策备忘录的专用 Skill，且容易滑向官话套话、商业/AI 黑话、编造数字或模仿历史人物口吻。本次改动服务 [PRODUCT.md](PRODUCT.md)“任务复杂时，能抓住关键”、“少而精”与“各自独立，不做强制编排”的方向，**零改动 `core/soul.md` 与 `upstream/`**。
- **扩展 [`skills/crux-first-reasoning/`](skills/crux-first-reasoning/SKILL.md) 激活范围与第 2 步**：
  - 在 `SKILL.md` frontmatter `description` 及 `agents/openai.yaml`（`default_prompt` 与精简 `short_description`）中显式纳入 `first principles` / `第一性原理、由表及里` 触发词，与既有 `dominant tension / binding constraint`（`主要矛盾、主次关系`）及全部负例跳过护栏（简单事实、机械清单、翻译、纯润色、直接执行）并存。
  - 在第 2 步 `Identify the dominant tension` 中内置第一性原理剥离动作：先剥掉沿袭惯例、类比和表面噪音，直抵底层物理、逻辑或组织现实，再将其放回当前阶段定位真正起主导作用的张力与翻转条件，明确避免把第一性原理做成盲目推倒重写的条件反射。
  - 在 [`skills/crux-first-reasoning/references/evaluation.md`](skills/crux-first-reasoning/references/evaluation.md)（新增用例 18–19）与 [`tests/core-routing.md`](tests/core-routing.md) 补充第一性原理正例与反例验收场景。
- **新增自维护跨语种写作 Skill [`skills/direct-prose/`](skills/direct-prose/SKILL.md)（20 → 21；自维护 9 → 10，归入 `writing` 能力层，模型可主动触发）**：
  - 覆盖需要鲜明立场与平实直白论证的**中/英文**观点文、方法论长文、问题剖析、评论、公开分享稿、演讲稿与锐利决策备忘录；给出 4 项核心工艺（看对象开口、围绕核心矛盾破立分明并严格保留原文证据/语义/确信度、用实在动词与事实取代中英文套话/官话/商业黑话/AI 新词/翻译腔、反角色扮演不喊口号及去标签检验）与中英双语对照改写表，附 `agents/openai.yaml` 与 `references/evaluation.md`。
  - 明确与相邻写作 Skill 的双向交接（同步更新 [`skills/crux-first-writing/SKILL.md`](skills/crux-first-writing/SKILL.md)）：判断未定时先走 `crux-first-reasoning`；写对象定义/术语表/README 首页/ADR 正文先走 `crux-first-writing`；剥离个人声音的受控技术英语归 `technical-english`；平稳内部中文工程方案与评审稿归 `technical-writing`；完整开发者文档结构归 `technical-documentation`。
- **将 `technical-language` 重命名为 `technical-english` 并收紧 `technical-writing` 边界（不改 `upstream/` 任何正文）**：
  - 在 [`scripts/build_plugins.py`](scripts/build_plugins.py) 中增加显式可选的 `source_name` 映射（默认仍严格校验与 `name` 一致），在 [`registry/skills.yaml`](registry/skills.yaml) 将原 `technical-language` 条目更名为 `technical-english`（`source_name: technical-language`，仍指向固定 `upstream/technical-language-skill` 不改正文），将其触发描述精准界定为刻意剥离个人声音的受控 ASD-STE100 英文技术文案（README 措辞、PR 说明、报错文案、发布说明与待翻译英文源稿），并将带个人立场的英文/中文评论与分享长文导向 `direct-prose`。
  - 仅通过 `registry/skills.yaml` 的 `description_override` 将 `technical-writing` 聚焦于平稳、克制的内部中文工程设计文档、RFC、评审稿与架构说明，移除对公开分享稿/观点文的宽泛重叠，并显式将需要鲜明立场与直白锐利表达的中英文文章导向 `direct-prose`。
- 精选数量变化：独立精选 Skill **20 → 21**；自维护 Skill **9 → 10**（新增 `direct-prose`）；固定上游第三方 Skill 保持 **11**（仍来自 6 个受监控 Git Submodule，`technical-language` 更名为 `technical-english`）；模型可触发 Skill **18 → 19**（显式调用保持 `retro` 与 `context-audit` 2 项）。同步更新 `registry/skills.yaml`（v25）、`registry/curation.yaml`（v19）、`profiles/core.yaml`（v18）、README、分发文档、Plugin 清单描述、`tests/core-routing.md` 及全部静态契约/回归测试。
- 未验证：本次仅完成本地构建、一致性检查、单元测试与三端 ZIP 打包校验；各客户端对 `crux-first-reasoning` 扩展后的“第一性原理 / first principles”触发率、`direct-prose` 与 `technical-english` / `technical-writing` 实际路由分界、ChatGPT / Claude Web Marketplace 同步，以及同模型有/无 A/B 行为效果均未实测。

## [0.1.25] - 2026-12-05

### Added & Changed — 折叠 6 仓 `context-audit` 实测补丁、封堵 CI 手改镜像漏洞、强化矛盾聚焦写作并吸纳自维护 Skill `inline-visual`（19 → 20）

- 情景：跨 6 个真实仓库试跑 `context-audit` 暴露出盘点重复计数、CJK 字节失真、误删脚本解析的 Markdown、未核查 CI 实际源码即误判规则已强制以及 Bucket 1 未覆盖散文互抄与过时漂移等 5 项共性问题；同时对本仓库自身审计抓出 3 个现实缺口（`verify-plugins.yml` 先 `--write` 后 `--check` 静默覆盖手改镜像、缺少全仓目录与配置一致性的通用单测、`docs/skill-lifecycle.md` 自相矛盾与已过时的 `v0.1.14` `HANDOFF.md`）；写作与面向人汇报实践表明，研究报告与定义说明须直接围绕核心矛盾展开、把背景巡礼与原始统计移至文末来源索引，且日常轻量内联图（`inline-visual`）已稳定复用于多端，应纳入仓库自维护。本次改动服务 [PRODUCT.md](PRODUCT.md) 的“少而精”、“各自独立，不做强制编排”与“一个来源，多端分发”，**零改动 `core/soul.md` 与 `upstream/`**。
- **Track A — `skills/context-audit/` 折叠 5 项 6 仓共性补丁**（保留 `disable-model-invocation: true` 与 `allow_implicit_invocation: false`）：
  1. 盘点去重：Git 仓默认 `git ls-files` 并通过 `realpath` 归并符号链接，显式排除 `.agents/`、`plugins/`、Git Submodule、vendored 上游与 `LICENSE`，单独列报 gitignored 本地运行态与冻结归档。
  2. 分层与 UTF-8 计量：按 **Always-loaded** / **On-demand / hybrid（按节拆分）** / **Deliverables & frozen archives** 三层统计，并列报 `bytes`、`chars`、`lines` 消除 CJK 字节 2–3× 失真。
  3. 运行时解析 Markdown 硬护栏：提出任何 Bucket 1 删除前必须 grep 代码库，禁止删除被脚本、linter、hook 或视图解析的 Markdown 章节。
  4. 核实强制器与阻断/非阻断边界：归类 Bucket 1/2 前必须读实际 CI/hook/linter 源码（确认违规确实失败而非静默掩盖漂移，且只读 Mode 1 不运行写缓存构建/测试工具）；Bucket 2 明确区分写时阻断检查（落地后删散文）与低频离线审计或纯文档仓延后检查（保留简明写时指引或显式记为延后）。
  5. 扩展 Bucket 1：纳入跨文档散文互抄、跨文档状态漂移及仍被现行规则链接的过时历史文档。同步扩充 `skills/context-audit/references/evaluation.md`。
- **Track B — 修复本仓自身审计抓出的 3 个实缺口**：
  1. 加固 [`.github/workflows/verify-plugins.yml`](.github/workflows/verify-plugins.yml) 与 [`scripts/build_plugins.py`](scripts/build_plugins.py)：将 `plugins/oydodo-skills/**`、`registry/curation.yaml`、`profiles/core.yaml` 纳入 PR 触发路径；在 `--write` 前检查本次 PR 是否改动任何构建生成的镜像路径，若改动则先执行 `scripts/build_plugins.py --check` 拦下所有手改或漂移镜像（不破坏仅改源头的 Dependabot/人工 PR）；将 `.agents/skills/` 与 `.agents/licenses/` 的 `--check` / `--write` 改为全目录核验与同步（替代 `v0.1.16` 仅按已登记条目核验的做法，情景：Pi `package.json` 暴露整个 `./.agents/skills`，放任未登记条目会同时绕过 `--check` 与 CI，同时仍完整保留 `.agents/plugins/`）；在 `--write`/`--check` 后新增 `--check-release-bump "$BASE_SHA"` 门禁，当打包内容相对 `${BASE_SHA}` 有变化时强制要求 `plugin.json` 版本号严格递增且 `CHANGELOG.md` 具备对应条目。合并去重各文档重复的“禁止手改镜像”警告，保留 [AGENTS.md](AGENTS.md) 唯一明确规矩。
  2. 新增通用全仓一致性与 CI 护栏单测 [`tests/test_catalog_parity.py`](tests/test_catalog_parity.py)：校验 `registry/skills.yaml`、`registry/curation.yaml`、`profiles/core.yaml` 与 `skills/*/` 全部目录的名称、路径与 `agents/openai.yaml` 一致性（捕获未注册孤儿目录或清单漂移），并校验 `verify-plugins.yml` 的镜像前检契约。
  3. 清理文档矛盾与历史包袱：修正 `docs/skill-lifecycle.md` 第 57 行与第 34 行 Dependabot 矛盾的过时表述；将 `HANDOFF.md`（`v0.1.14`）中唯一仍有效的“不做跨平台 Hook 抽象”情景并入 `AGENTS.md` 与 `PRODUCT.md` 后删除 `HANDOFF.md`（全仓零残留引用）。
- **Track C — 围绕核心矛盾写正文，并吸纳自维护 Skill `inline-visual`（19 → 20；自维护 8 → 9）**：
  - 强化 [`skills/research/SKILL.md`](skills/research/SKILL.md)（Step 3 及完成检查）与 [`skills/crux-first-writing/SKILL.md`](skills/crux-first-writing/SKILL.md)（Step 2）及对应 `references/evaluation.md`：以平实直白的语言要求正文围绕核心矛盾或对象本质组织，用一手证据讲清各方案在什么条件下成立、在实践中何处失效、取什么舍什么、所选路径的代价以及何种条件变化会推翻结论；将背景巡礼、功能清单与原始统计（commit SHA、LOC、测试数、冗长 `file:line` 追踪）移至文末来源索引或链接文件。
  - 新增自维护模型可触发 Skill [`skills/inline-visual/SKILL.md`](skills/inline-visual/SKILL.md)（附 `agents/openai.yaml` 与 `references/evaluation.md`，归入 `presentation` 能力层）：定义四档视觉阶梯（纯文本护栏 / L0 原生 Mermaid 默认零工具开销 / L1 ≤150 行零 SVG 非卡片静态 HTML / L2 独立整页转交 `visual-explainer`）、L0 排版与克制文字语义色规范、L1 七种非卡片 CSS 形态（含第 7 种围绕核心矛盾的统一机制对比）、反卡片汤、图后只留核心结论与 1–2 个拍板点、纯文本终端优雅降级，以及严格跳过所有 Agent 间通信与单点简答的护栏。
- 精选数量变化：独立精选 Skill **19 → 20**；自维护 Skill **8 → 9**（新增 `inline-visual`）；固定上游第三方 Skill 保持 **11**（仍来自 6 个受监控 Git Submodule）；模型可触发 Skill **17 → 18**（显式调用保持 `retro` 与 `context-audit` 2 项）。同步更新 `registry/skills.yaml`（v24）、`registry/curation.yaml`（v18）、`profiles/core.yaml`（v17）、README、分发文档、Plugin 清单描述、`tests/core-routing.md` 及全部静态契约/回归测试。
- 未验证：本次仅完成本地构建、一致性检查、单元测试与三端 ZIP 打包校验；GitHub Actions 上真实 PR 的 `verify-plugins.yml` 远端触发、各客户端对 `inline-visual` 的真实触发与渲染效果、ChatGPT / Claude Web Marketplace 同步，以及新版 `context-audit`/`research`/`crux-first-writing` 的同模型有/无 A/B 行为对比均未实测。

## [0.1.24] - 2026-12-04

### Added — 新增自维护显式调用 Skill `context-audit`（18 → 19）

- 情景：跨仓库长期演进后，Agent 可读散文（`AGENTS.md`、`CLAUDE.md`、Skill、编辑器规则、架构/规格文档）容易沉淀出与代码/环境重复的缓存或本可用 linter/类型/测试机械校验的规则，持续消耗上下文窗口，而剩余散文是否真能带来可验证收益缺乏统一实证协议。本次改动直接服务 [PRODUCT.md](PRODUCT.md) 的“少而精”、“各自独立，不做强制编排”与 Success Criteria（同任务有/无对比检验实效），**不改动 `core/soul.md`**。
- 新增自维护显式调用 Skill [`skills/context-audit/SKILL.md`](skills/context-audit/SKILL.md)（48 行 / 7,646 B，附 `agents/openai.yaml` 与 `references/evaluation.md`，归入 `agent-quality` 能力层）：
  - **显式调用与全局只读边界**：声明 `disable-model-invocation: true`（Claude）与 `policy.allow_implicit_invocation: false`（Codex），零常驻上下文负载；`context-audit` 仅限手动或定时显式调用（`retro` 仍严格仅限用户直接请求，不用于定时任务），不自动触发于常规编码、单篇文档润色（归 `writing-for-agents`）或单会话日志复盘（归 `retro`）。Mode 1 与 Mode 2 对目标仓库工作区及 `.git` 元数据均默认只读：定时/无人值守运行绝不修改目标仓，Mode 2 仅可在评分后销毁的独立临时克隆（或基于该克隆的 worktree，绝不使用共享目标仓 `.git` 元数据的 linked worktree）内写入；无论是删散文还是把规则/反复失败模式转为测试或 lint，均须用户显式授权（优先独立分支）。
  - **Mode 1 — 静态审计与机械化收口（`audit`，定期/定时巡检默认模式）**：盘点仓库全部 Agent 可读散文并记录精确字节/行数，在 Skill/文档产品仓先区分交付物与 Agent 治理/引导散文；将治理/引导声明按 3 个互斥桶分类（纯描述性复述或已被代码/CI/类型/环境强制 → 候选删除；尚未被自动化检查强制的规范性规则，即使当前目录恰好符合该约定也归本桶 → 转为可执行检查后删散文；不可约判断 → 精简候选保留，配合 `writing-for-agents` 收紧），输出只读评分卡与人工把关清单。
  - **Mode 2 — 预注册盲评 A/B/C 消融（`ablate`）**：选 1–2 个带客观 Rubric 与压力探针的真实任务，显式保护低频/超纲专项 Skill 不因 2 题未打开而被误删；在测试集合粒度跑前预注册数值剪枝阈值（如中位数至少 +2 分）；在独立临时克隆的干净提交上对 A（全量）/ B（仅领域指令）/ C（极简根指令）各跑 3 次独立复现；同时审计宿主注入上下文/规则与执行工具轨迹，受污染或失盲的复现不得计入中位数（须干净重跑，否则该条件标为 `inconclusive` 且不套用剪枝阈值）；剥离标识后由独立裁判模型 + 自动化探针盲评；按测试集合粒度报告结果，单文件删除须另具单文件消融或域内未打开实证，且反复失败转测试/lint 同样走人工授权。明确诚实边界：宿主无隔离多跑能力时仅跑 Mode 1 并标明 Mode 2 未执行，严禁虚报消融结果。
- 精选数量变化：独立精选 Skill **18 → 19**；自维护 Skill **7 → 8**（`independent-judgment`、`interview-me`、`crux-first-reasoning`、`scout`、`research`、`crux-first-writing`、`codegraph`、`context-audit`）；固定上游第三方 Skill 保持 **11**（仍来自 6 个受监控 Git Submodule）。同步更新 `registry/skills.yaml`（v23）、`registry/curation.yaml`（v17）、`profiles/core.yaml`（v16）、README、分发文档、Plugin 清单描述、`tests/core-routing.md` 及全部静态契约/回归测试（覆盖 `retro` 与 `context-audit` 双显式边界以及其余 17 项模型可调用约束）。
- 未验证：本次仅完成本地构建、一致性检查、单元测试与三端 ZIP 打包校验；各客户端对 `disable-model-invocation: true` / `allow_implicit_invocation: false` 的实际运行时执行、ChatGPT / Claude Web Marketplace 同步，以及 `context-audit` 在真实业务仓与 Skill 仓运行 Mode 1/Mode 2 的端到端行为效果均未实测。

## [0.1.23] - 2026-12-04

### Added & Changed — 新增自维护轻探路 Skill `scout`（17 → 18），并将 `interview-me` 升格为自维护 Skill

- 情景：真实跨会话探路实践表明，多轮模糊问题的“轻探路”与长期项目协调属于正交职能，不应绑死在单一协调层或外部 Issue Tracker 上；同时上游 `interview-me` 虽具备扎实的单题附猜测访谈工艺，但正文硬编码了 5 个本仓未安装的外部下游 Skill（`idea-refine`、`spec-driven-development`、`planning-and-task-breakdown`、`doubt-driven-development`、`source-driven-development`）及 `docs/intent/[topic].md` 路径，容易诱导 Agent 推荐断链工具。本次改动服务 [PRODUCT.md](PRODUCT.md)“少而精”与“各自独立，不做强制编排”的方向，不改动 `core/soul.md`。
- 新增自维护轻探路 Skill [`skills/scout/SKILL.md`](skills/scout/SKILL.md)（34 行 / 4,233 B，附 `agents/openai.yaml` 与 `references/evaluation.md`，归入 `investigation` 能力层）：1 页零 Tracker、可跨仓复用的轻探路协议——先锚定 `Destination` 与 `Out of scope`，每轮仅推 1–2 个尖锐的 `Frontier` 探针并将未明朗分支停放为 `[fog]`，按需路由给原生 Skill（`interview-me` / `research` / `prototype` / `grilling`；无 Tracker 仓库委派 `prototype` 时直接把原型路径与结论记入探索笔记或 ≤3 轮对话）并在路径清晰后退出至常规执行，明确不劫持单一的 `interview-me` / `research` / `prototype` / `grilling` 或明确小任务；单会话 ≤3 轮收敛不落盘，>3 轮、跨会话或需保留重要否决路径时使用扁平 `docs/notes/YYYY-MM-DD-<slug>.md`（`[探索中]`，随探索进展在 `## 探路脉络` 记录关键进展、否决分支与 `[fog]`），人类拍板后原地翻态（`[现行]` / `[暂缓]` / `[否决]`，不搬家）、补齐页首倒金字塔 3 行（结论与关联 / 含口语别名与废弃歧途的触发场景 / 复议条件）、冻结文末 `## 探路脉络`，在归属现行文档留 1 行直链（不以未定案 `[探索中]` 污染父级 README），并提醒清理活跃工作台（若存在）。
- 将 `interview-me` 升格为仓库自维护 Skill（[`skills/interview-me/SKILL.md`](skills/interview-me/SKILL.md)，237 行 / 15,363 B，附 `LICENSE`、`agents/openai.yaml` 与 `references/evaluation.md`，保留 `addyosmani/agent-skills@aeac41d` MIT 版权与许可声明，构建同步镜像至 `.agents/skills/interview-me/LICENSE`、`plugins/oydodo-skills/skills/interview-me/LICENSE` 及三份 ZIP）：完整保留 6 步单题附猜测访谈、置信度与缺口理由、want-vs-should-want 探针、强制 `Out of scope` 复述、显式 yes 门禁、Terminal Turn 立即停轮、95% 预测检验与红旗/核查清单；彻底移除上述 5 个未安装外部下游 Skill 引用，替换为原生协作栈（`scout`、`research`、`prototype`、`grilling`）与扁平 `docs/notes/YYYY-MM-DD-<slug>.md` 可选持久化约定，并清理不再使用的 `upstream/addyosmani-agent-skills` Git Submodule、`registry/skills.yaml` 中的 `upstreams.addyosmani` 及 `.github/dependabot.yml` 监控项。
- 精选数量变化：独立精选 Skill **17 → 18**；自维护 Skill **5 → 7**（`independent-judgment`、`interview-me`、`crux-first-reasoning`、`scout`、`research`、`crux-first-writing`、`codegraph`）；固定上游第三方 Skill **12 → 11**，受监控上游 Git Submodule **7 → 6**（移除 `upstream/addyosmani-agent-skills`）。同步更新 `registry/skills.yaml`（v22）、`registry/curation.yaml`（v16）、`profiles/core.yaml`（v15）、README、分发文档、`tests/core-routing.md` 及全部静态契约/回归测试。
- 未验证：本次仅完成本地构建、一致性检查、单元测试与三端 ZIP 打包校验；各客户端运行时发现与自动触发、ChatGPT / Claude Web Marketplace 同步，以及新增 `scout` 与自维护 `interview-me` 的同模型有/无 A/B 行为效果均未实测。

## [0.1.22] - 2026-12-04

### Changed — 退役 `wayfinder`（18 → 17），并将 `research` 升格为自维护 Skill

- 情景：真实项目中，`wayfinder` 的前置式长链决策盘问与“实践先行、边探边修正”的节奏冲突，且耦合外部 Issue Tracker 假设，从未顺畅跑通；与此同时，跨会话调研沉淀中“一手资料核验 + 正反两面证据等重记录（含否决理由、红线与盲区）+ 默认落盘”属于调研方法本身，不应由 Coordinator 编排层代劳。本次调整服务 [PRODUCT.md](PRODUCT.md)“少而精”与“各自独立，不做强制编排”的方向。
- 移除 `wayfinder` 并取消单成员的 `navigation` 能力层：从 `registry/skills.yaml` 移除精选条目、退回 `registry/curation.yaml` 的 `not_selected.matt`，并清理 `profiles/core.yaml`、README、分发文档与 Plugin 清单中的 Wayfinder 描述与示例提示词。同源 Matt 的其余 6 项 Skill（`grilling`、`domain-modeling`、`prototype`、`diagnosing-bugs`、`writing-for-agents`、`retro`）继续从固定提交原样构建，`retro` 仍保留 `disable-model-invocation: true` 与 Codex `allow_implicit_invocation: false`。
- 将 `research` 从上游 12 行简版升格为仓库自维护 Skill（[`skills/research/SKILL.md`](skills/research/SKILL.md)，29 行 / 3,506 B，附 `agents/openai.yaml` 与 `references/evaluation.md`，保留 `mattpocock/skills@59db609` MIT 来源标注）：明确一手资料校验、正反两面证据等重记录（优点与缺点/否决理由/许可与安全隔离红线/缺失原语/盲区并重）、本质优先分层结构、默认沉淀为仓库引用文档，以及零 Issue Tracker 依赖和顶层可委派、已作为 Worker 时直接执行不嵌套派生的运行时边界。
- 精选数量变化：独立精选 Skill **18 → 17**；固定上游第三方 Skill **14 → 12**（其中 Matt **8 → 6**，其余上游 6 项不变，仍来自 7 个固定 Git Submodule）；自维护 Skill **4 → 5**（`independent-judgment`、`crux-first-reasoning`、`crux-first-writing`、`codegraph`、`research`）。同步更新 `tests/core-routing.md` 及全部静态契约/回归测试。
- 未验证：本次仅完成本地构建、一致性检查、单元测试与三端 ZIP 打包校验；各客户端运行时加载与发现、ChatGPT / Claude Web Marketplace 同步，以及自维护 `research` 相对旧版 12 行简版的同模型有/无 A/B 行为效果均未实测。

## [0.1.21] - 2026-12-03

### Changed — 强化本质优先、主次分层表达（反平铺罗列）与「最小而完整」尚简原则

- 情景：在真实多阶段工作流试点中，即使已加载 `Oydodo Soul`，Agent 在完成 6 阶段试点后仍输出了约 6,000 字的平铺审计清单（主机元数据、6 行子任务过程表、大段 `file:line` 清单与原始 lint 日志），直到用户打断要求不要罗列内容，才给出真正的本质判断（防幻觉与校验质量扎实，但日常使用过重过慢，适合攒批实料或定期体检）。这暴露出两个问题：一是 `core/soul.md` 强调证据严谨，却缺少面向人的分层表达约束，产生“把过程材料堆砌误当严谨”的二阶效应；二是「尚简」需明确为**最小而完整（麻雀虽小，五脏俱全）**，防止以残缺实现或跳过必要闭环冒充简明。本版服务 [PRODUCT.md](PRODUCT.md)“任务复杂时，能抓住关键”以及更可靠地判断问题并交付结果的方向，不新增 Skill 或 Hook。
- 更新单源常驻 Soul [`core/soul.md`](core/soul.md)（由 37 行 / 5,577 B 微增至 **38 行 / 6,177 B**，+1 行 / +600 B）：在「由实践立判断」明确一手证据须由表及里提炼为本质判断、不以材料堆砌冒充认识；在「执本与尚简」明确**尚简是最小而完整（麻雀虽小，五脏俱全）**；在「因势与守虚」新增**面向人的表达与综合汇报**规则——先给本质判断与主导张力，再按主次层级只选决定性证据，绝不平铺过程日志、子任务全表或原始路径清单替代判断（完整明细留链接或按需展开，仅在用户明确索要清单时直接列出）。
- 同步更新深度参考 [`docs/soul/dialectical-materialism.md`](docs/soul/dialectical-materialism.md)、[`docs/soul/dao-de-jing.md`](docs/soul/dao-de-jing.md) 与 [`docs/soul/README.md`](docs/soul/README.md)，补齐“证据支撑本质而非平铺罗列”、“严谨诱发平铺罗列”的知反二阶效应与“最小而完整”的尚简阐释，保持与 `core/soul.md` 零漂移。
- 对齐两个 `crux` Skill：[`skills/crux-first-reasoning/SKILL.md`](skills/crux-first-reasoning/SKILL.md) 强化多阶段试点/审计/状态综合汇报的本质优先与分层结构要求，并补充用例 17；[`skills/crux-first-writing/SKILL.md`](skills/crux-first-writing/SKILL.md) 强化从本质分层展开、反对平铺罗列，明确与 `core/soul.md`、`crux-first-reasoning` 的边界分工（持久定义与说明文稿归 `crux-first-writing`，日常对话与试点/状态综合归 `core/soul.md` 与 `crux-first-reasoning`），并补充用例 6。精选独立 Skill 仍为 **18** 项不变。
- 扩充 [`tests/core-routing.md`](tests/core-routing.md)（新增 G10 多阶段试点汇报与反平铺罗列、G11 尚简即最小而完整）及 [`tests/test_semantic_boundaries.py`](tests/test_semantic_boundaries.py)、[`tests/test_core_hook.py`](tests/test_core_hook.py) 的静态契约断言，覆盖源头与生成副本一致性。
- 未验证：常驻 Soul 新增 600 B 的每轮上下文代价与实际跨客户端运行时行为改善（是否真正减少平铺罗列、保持最小而完整）均未实测，尚无同模型有/无对照 A/B 验收；本地编译、构建一致检查、单元测试与三端 ZIP 打包仅验证产物与静态契约，不代表各客户端已自动加载或运行时行为已达标。

## [0.1.20] - 2026-12-01

### Changed — 退役 `philosophical-foundation`（19 → 18），升格为三源融合单源常驻 Soul

- 情景：哲学与认识底色不适合作为按需触发的 Skill，且本地全局 `AGENTS.md`（旧版长文）、`skills/philosophical-foundation/SKILL.md`（含 `v0.1.19`）与 `core/always-on.md` 长期形成三源漂移；同时跨项目常驻 Coordinator 实践暴露出「涌现」认识论缺口（积木自然涌现有效层时，应识别描述而非妄造重引擎），原思想文档亦缺少《实践论》。
- 新增单源精炼常驻 Soul [`core/soul.md`](core/soul.md)（37 行 / 5,577 B，取代 2,590 B 的 `core/always-on.md`），融汇三大思想核心：**毛泽东《矛盾论》《实践论》**（结构主次与实践校验闭环）、**老子《道德经》**（知反、不执、尚简、因势、守虚、知止）、**约翰·霍兰德《涌现：从混沌到有序》**，并将 `v0.1.19`「语义与机制边界」及四类伪涌现防滥用护栏合流进同一套结构与边界判断。个人偏好段继续留在用户本地全局配置，不进仓库 Soul。
- 新增按需深度参考目录 [`docs/soul/`](docs/soul/README.md)（`README.md`、`dialectical-materialism.md`、`dao-de-jing.md`、`emergence-and-boundaries.md`），避免将长篇原典塞入常驻上下文。
- 从 `skills/` 与 `registry/skills.yaml` 移除 `philosophical-foundation`（精选独立 Skill **19 → 18**；保留 `independent-judgment` 与 `crux-first-reasoning` 为按需判断 Skill）；`core/hooks.json` 的现有 fail-open `SessionStart` Hook 改指 `core/soul.md`，不新增跨平台 Hook 抽象或 Pi Extension。
- 构建脚本同步将 `core/soul.md` 镜像为 `.agents/SOUL.md` 并随 `oydodo-skills-agents.zip` 分发（绝不写入 `.agents/AGENTS.md` 以免覆盖用户配置）；将原 `philosophical-foundation/references/evaluation.md` 的行为用例与实践论/涌现正反例完整收拢至 `tests/core-routing.md`（G1–G9）并更新全部静态契约测试。
- 未验证：常驻载荷由 2,590 B 增至 5,577 B 所带来的每轮额外 token 成本与实际 A/B 行为收益尚未实测；本地静态构建、一致性检查、单元测试与三端 ZIP 打包亦不证明各客户端已在真实会话中自动加载 Soul（`SOUL.md` 不会由客户端自动发现，仍需挂载到各端全局指令入口或信任 Plugin Hook），也不证明 Web Marketplace 同步已生效。

## [0.1.19] - 2026-11-24

### Changed — 语义与机制边界判断及 Project 实例复用预检

- 情景：P6 `Trusted Main Admission`、P8 `create-unsectioned` 与 `serviceName` 依赖 `hasSection`、P10 `cps_mcp_service.py` / `cps_coordinator` 暴露出同一类偏差——把职责、可选关系、偶然相关性或实例隔离差异未经论证地升级为特权身份、独立操作或专属实现。
- 在自维护的 `skills/philosophical-foundation/SKILL.md` 中加入「语义与机制边界」规则：新增概念、机制、服务或适配器前核实真实语义、约束来源与合法反事实，区分对象属性、操作语义、实例配置/部署与实现层次，先检查通用工厂与启动入口，并将调用方、契约、测试、部署与安全边界纳入完整比较；明确保留真正独立的生命周期与权限边界，可信安全威胁不必等到事故发生。
- 在 `core/always-on.md` 第 5 条增加一句简明提示；微调 `ponytail` 在 `registry/skills.yaml` 的 `description_override`，使项目/租户专属服务与 MCP 编码任务更易触发已有最小完整实现检查，保持上游 Skill 正文与固定提交不变，不新增 Skill、审核门禁、Hook 或第三方 fork。
- 新增 `tests/test_semantic_boundaries.py` 并在 `tests/core-routing.md` 补充 P6、P8、P10（C1–C3）正反行为用例。
- 未验证：静态构建、分发检查与用例文本不证明独立 Agent 运行时已按此设计触发或避免了过度工程，跨客户端真实行为仍需实测。

## [0.1.18] - 2026-11-14

### Fixed — 插件里只留一份插件清单

- 构建复制 Skill 时不再带上上游自己的 `.claude-plugin/` 和 `.codex-plugin/`。`visual-explainer` 的源路径是上游的整个插件目录，它的 `.claude-plugin/plugin.json` 一直跟着进了 `plugins/oydodo-skills/skills/visual-explainer/`，于是插件里套着另一个插件的清单。
- 情景：claude.ai 添加 `oydodo/skills` 为 Marketplace 时报 “Marketplace sync failed”，删掉旧来源重加仍失败。账号里最后同步成功的是 0.1.10；0.1.11 正是首次加入 `visual-explainer` 的一版，此后再没同步上。本地 `claude plugin validate` 对 Marketplace 和插件都通过，所以只能从同步前后的差别找原因；嵌套的插件清单是这一版新出现、又最像会让同步方认错插件的东西。
- 未验证：这是按时间对应推出的原因，修好后要在 claude.ai 重新同步一次才能确认。若仍失败，下一个怀疑对象是同一 Skill 带进来的 `commands/`、`mcp/server.mjs` 和 `extension.ts`。

## [0.1.17] - 2026-11-14

### Added — 自维护写作 Skill `crux-first-writing`（18 → 19）

- 新增 `skills/crux-first-writing/`：写或改“讲某样东西是什么”的文字时，先从它在整体里的位置找出本质，用一句正面的话说出，再从本质展开全文；逐句检验“这句是否在说对象现在的性质”，说被否决做法或旧版本的句子移到决策记录或 CHANGELOG；每次修改都从本质重写受影响的整段。附 `references/evaluation.md`。
- 情景：Codas 本体里 link 的定义四句话全在讲它不是什么、不做什么，没有说出本质。查下来，文档在逐条反馈中被逐句修补，每做一次减法就留下一句告别句，写成了旧版的差分。`crux-first-reasoning` 管判断，触发条件是决策和诊断，且跳过文字修改，写定义时不会加载；现有写作 Skill 只零散地管“不是X而是Y”这类句式。
- 配合顺序：`crux-first-reasoning`、`independent-judgment` 先定什么是真的、什么是主要的；本 Skill 定本质和组织；`technical-documentation`、`technical-writing`、`technical-language`、`writing-for-agents` 再管文体和措辞。
- 未验证：Agent 是否在写定义、改文档时实际触发本 Skill，以及有无对比的效果。

## [0.1.16] - 2026-11-13

### Changed — 构建只管自己生成的条目

- `scripts/build_plugins.py` 和 `scripts/package_plugins.py` 现在只检查、覆盖、打包 `.agents/skills` 与 `.agents/licenses` 里由注册表生成的条目（按本次生成和上一次生成的名单），不再把整个目录当作自己的。别的工具放进这些目录的东西，构建不报“不一致”，也不会删除，发布的 ZIP 也不含它们。
- 情景：Codex 只凭 Codas 安装说明往本仓库安装时，在“Skill 要放进 `.agents/skills/`，而该目录由构建生成并整体检查”处停下并请维护者定归属。维护者的判断：构建本来就不该碰自己范围之外的东西，所以改构建，而不是给 `codas-*` 开例外。
- 影响：`package.json` 里 Pi 的 skills 路径指向整个 `.agents/skills`，所以用 Git 包安装本仓库的 Pi 用户，装了别的工具的 Skill 后也会一并拿到。这是已知代价，未做处理。

## [0.1.15] - 2026-11-09

### Changed — 现行规矩回到仓库各处，CHANGELOG 只记版本

- 删除原来文末的 “Design contract” 一节。它写的是一直有效的规矩，放在版本记录里，Agent 要从历史条目中翻找；规矩一改，又会和旧版本的说法对不上。内容搬到：根目录 `AGENTS.md`（只改源头、“做好了”分层、新旧规矩冲突先比情景），`skills/README.md`（三个核心各自独立、怎样算改好了），`core/README.md`（常驻提醒的边界）。“想问题的顺序”本来就写在 `crux-first-reasoning` 正文里。
- 新增 `PRODUCT.md`（方向、取舍、不做什么、成功标准），`AGENTS.md` 与只引用它的 `CLAUDE.md`（新会话的 Agent 进门先读），`skills/README.md`、`scripts/README.md`（说明这两个目录是什么）。
- 情景：在本仓库试用 Codas。仓库已经写有目标、决定和流程，但新开会话的 Agent 没有一个会主动去读的入口。

### Compatibility

- 没有修改任何 Skill 正文。随插件分发的 `CHANGELOG.md` 不再包含设计契约；契约本来是写给维护本仓库的 Agent，这些规矩现在在仓库的 `AGENTS.md` 和各 README 里。

## [0.1.14] - 2026-10-31

### Added — Pi Git Package 批量安装与更新

- 新增仓库根目录 `package.json`，在 `pi.skills` 声明 `./.agents/skills`：Pi 现在可以通过 `pi install git:github.com/oydodo/skills` 将当前 18 项精选 Skill 作为**一个 Git Package** 安装，使用 `pi update --extensions` 批量更新安装的 Package。
- Pi Package 仅声明已有的生成目录，无专属 Skill 复制、Extension、`npm scripts` 或额外服务；一套 `registry/skills.yaml` 继续生成原生 `.agents` 和 ChatGPT / Claude Plugins。
- 保留 `.agents/skills` 作为 Codex / Pi / DSH 跨项目原生兼容入口；Codex Plugin 依然作为安装、统一更新及可选可信 Hook 的管理层。两者加载相同 Skill 正文，不应声称 Plugin 自动提高推理质量。
- 新增配置契约测试和 Pi 更新文档。Git 安装不附 `@tag` / `@commit` 才能跟踪主分支；`pi update` 只更新 Pi CLI，Package 统一更新使用 `pi update --extensions`。本机安装、实际路由及重复 Skill 冲突仍需在 Pi 客户端验收。

## [0.1.13] - 2026-10-31

### Added — 通用 Agent Skills 分发（Codex / Pi / DSH）

- 将 `.agents/skills/<name>/SKILL.md` 及其脚本、参考文件、`agents/openai.yaml` 设为 **Codex、Pi 和 DeepSeek Harness 的优先本地发现入口**；按标准目录命名，兼容这三个 Agent 的原生项目级 Skill 扫描，不创建重复的 `.pi/skills`、`.dsh/skills` 或 `.codex/skills`。
- `scripts/build_plugins.py` 从唯一的 `registry/skills.yaml`、自维护 `skills/` 和固定的 `upstream/` 提交构建同一棵 Skill 树，同时生成根目录 `.agents/{skills,licenses,SOURCES.md,CHANGELOG.md}` 和原有 `plugins/oydodo-skills/`。两份是**生成的分发产物**，而不是两套可人工编辑的源代码；构建检查可检测两者不一致。
- 新增 `oydodo-skills-agents.zip`，可直接解压到任意项目根目录（或用户 Home）供 Codex、Pi、DSH 识别，并保留单独的第三方许可、来源和版本变更记录。与 ChatGPT / Claude 两份 Plugin ZIP 共用一次生成、同版本测试和 GitHub Release。
- 保留 `.agents/plugins/marketplace.json` 供 ChatGPT Marketplace 使用；**通用 ZIP 不包含 Marketplace 配置、Plugin Hooks 或自动执行脚本**。现有 Plugin 安装/分发路径仍兼容，不要求网页端理解原生本地文件系统。

### 兼容与验收边界

- 推荐 Codex **优先使用 `.agents/skills`** 的原生发现；在同一个作用域内避免同时启用同名 Plugin Skill 和原生 Skill，防止重复出现。Pi 需要项目已信任，DSH 的 `.dsh/skills` 优先级高于 `.agents/skills`，如果本机已有同名 Skill 应先处理覆盖关系。
- 保留 `retro`、`wayfinder` 的 `disable-model-invocation: true` 和 Codex `allow_implicit_invocation: false`；不增加新的常驻 Hook。某些平台/版本可能不支持全部扩展字段，需单独验证实际触发和插件生命周期。
- CI 可验证目录、资源、许可、ZIP 格式与内容一致，但 **Codex/Pi/DSH 的真实运行时发现，以及 GitHub Release 至本机的更新同步，仍须在实际客户端独立验收**。本轮仅建立发行能力，不自动覆盖用户电脑上的旧 Skill。

## [0.1.12] - 2026-10-30

### Added — Matt 的 Agent 质量闭环（15 → 18）

- 从已固定的 [mattpocock/skills](https://github.com/mattpocock/skills) Submodule commit `59db609eb1e18aaf59b63284d0e52255aff0c63c` 精选三个原版 Skill（不升级整个上游，也不复制或改写正文）：`writing-for-agents`（Agent 指令质量）、`diagnosing-bugs`（复杂故障的可复现反馈闭环）、`retro`（基于证据的 Agent 会话复盘）。
- 精选数量 **15 → 18**；第三方 **11 → 14**、自维护 **4** 项不变。三个新增 Skill 均按需使用，不写入全局常驻 Hook；`retro` 必须用户主动调用，`diagnosing-bugs` 不用于常规小修，`writing-for-agents` 不用于普通文稿。
- 两类 Agent 指令相关 Skill 可以配合使用：`retro` 原版引用 `writing-for-agents`，全部参考文件、脚本和 MIT License 随 Plugin 打包；新增目录与触发边界的静态测试。

### Fixed — Claude / Codex 的隐式调用语义

- 修复生成器只保留 `name` / `description`，导致上游 `disable-model-invocation: true` 丢失的问题（已选中的 `wayfinder` 也受影响）。今后保留该用户主动调用标志，并确保对应 `agents/openai.yaml` 中 `policy.allow_implicit_invocation: false`；源 Skill 正文保持不变。
- 该字段的跨客户端支持存在差异：GitHub Actions、压缩包和静态断言验证不等于 ChatGPT Web / Claude Web 或本地真实触发验收。使用前应分别做显式调用与非匹配任务的负例验证。

## [0.1.11] - 2026-10-30

### Added — Agent 可视化汇报能力（Visual Explainer）

- 从 MIT 开源的 [nicobailon/visual-explainer](https://github.com/nicobailon/visual-explainer) 引入 **v0.14.0**，固定 Git commit `5f378868e0ea745a6284b51e710c390f0c76f72c`，作为第 **15 个独立 Skill**。通过 Git submodule 管理版本，保持 upstream `SKILL.md`、HTML 渲染 kit、模板与参考文件原样；构建时复制至 ChatGPT/Codex 和 Claude 两套 Plugin 包，保存 MIT 和随附第三方许可证。
- 适用于可视化解释、架构/流程、方案比较、审查结果、研究与项目进展回顾、数据图表及演示页面。首屏优先呈现关键结论及图示，让读者理解事实、关系、变化与下一步，而非堆砌装饰性图形。
- 在 `registry/skills.yaml` 使用受控的 **description_override**：仅在用户明确要求可视化，或任务与交付场景确实需要视觉表达时触发；避免普通答复、简短进展、简单表格无端变成 HTML。提供选择与降级说明，不修改上游 Skill 正文。
- 从精选清单的 `not_selected.other` 移出此前盘点过的 `visual-explainer`；精选数 **14 → 15**，固定版本第三方 **10 → 11**，自维护 Skill 仍为 **4**；三个核心判断 Skill 的职责和常驻 Hook 均不变。

### Compatibility and verification

- 本地 Node + 文件系统允许使用内置 `kit/render.mjs` 输出自包含 HTML；浏览器可用时进行视觉检查。**Web Plugin 的 Skill 安装不代表浏览器/Node/本地文件执行权限自动开放**；缺少产物能力时选用客户端原生图表/流程图等安全降级，不虚构 HTML 文件或已打开的浏览器。
- 发布后需分别验证真实 Agent 的触发、HTML 输出和可读性。GitHub 构建、文件存在和静态/无浏览器渲染测试仅证明分发/基本渲染，不证明所有客户端的自动触发、文件打开和渲染质量。

## [0.1.10] - 2026-10-30

### Added — 开源 CodeGraph 作为第 14 个按需 Skill

- 增加 [`codegraph`](skills/codegraph/SKILL.md)：面向跨文件调用链、函数依赖、变更影响范围、受影响测试与代码理解的**可选工具适配 Skill**。它采用独立于三个核心判断 Skill 的触发边界。
- 技术来源为 MIT 开源的 [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)，按文档固定上游 **v1.6.2**（commit `6560052a6f856855d3f71eee838fd66ccfa4285d`）；仅维护轻量 Agent 用法指导，不复制整套 CodeGraph 应用，也不自动升级第三方工具。
- 更新精选注册表、分类、Plugin 元数据、双平台发布范围与校验测试：从 **13 个 Skill 扩展为 14 个**，其中三个仍是核心判断 Skill，第 14 个是工具适配层，不改变全局常驻原则。
- 原精选记录里排除过的 Codas 项目专用 `codegraph` 与本次新增的通用开源 CodeGraph 并非同一个 Skill；在 `registry/curation.yaml` 中保留历史排除含义并明确区分。

### Boundaries

- **Skill 不是工具本体**：安装 Plugin 不会安装 CodeGraph CLI、配置 MCP 服务器、修改 Agent 全局设置或为任意仓库构建索引；本地使用前需要按授权完成工具部署和 `codegraph init`。
- 不把 CodeGraph 加进 `core/always-on.md` / SessionStart Hook；需要时再触发，简单任务正常直接执行。CLI、MCP、索引不可用或 Web 环境无法访问本机时，使用普通仓库检索方法继续工作，不因可选工具缺失中止任务。
- 发布构建和静态检查**不构成**真实 CodeGraph CLI/MCP 使用效果或跨客户端自动触发的证明；需后续以实际仓库任务分别验证。

## [0.1.9] - 2026-10-30

### Added — 正式版本交接

- 新增根目录 `CHANGELOG.md`：记录近期核心方法的演进依据，明确跨平台 handoff 的设计契约。
- 构建流程将其打包为 Plugin 根目录的 `CHANGELOG.md`，随 ChatGPT/Codex 与 Claude 两份分发包提供；`core/always-on.md` 只保留轻量常驻规则及此文档的按需入口，不注入整份历史。
- 后续涉及 Plugin 内容的版本发布，要求更新对应版本的变更记录；打包及 CI 校验版本号和记录一致性。GitHub Release 使用对应版本的 Changelog 内容，而不是泛泛的固定发行说明。

### Compatibility

- **没有修改三个核心 Skill 的方法论正文**；这次是把既有决定正式化并接入分发与发布链路。

## [0.1.8] - 2026-10-30

### Added — Plugin 内的轻量常驻核心（[PR #4](https://github.com/oydodo/skills/pull/4)）

- `core/always-on.md` 汇总独立判断、主要矛盾优先、关键不确定性从属、关键论证、系统视角与适度行动，并附三个核心 Skill 的本地路径及 GitHub 链接。
- 新增可选 `SessionStart` Hook（`startup|resume|clear|compact|fork`），在支持的**本地运行时**按需注入；不把完整 Skill 全部塞入上下文。
- **Fail-open**：规则文件缺失、不可读或为空时，静默跳过且退出成功，避免 Agent 因辅助指引失效而无法启动。构建阶段则对缺失/无效配置严格报错。
- Plugin 构建、双平台 ZIP、CI 与 Hook Shell 级验证通过；**不等于**已在真实 Codex/Claude Code 客户端验证信任、启动和压缩后的注入。

### Boundaries

- Hook 只用于**辅助判断**，不能承担安全拦截职责；fail-open 不应套用于安全控制。
- **ChatGPT Web / Claude Web 安装 Plugin 不等于全局常驻**：Web 的 Skill 依然按需调用；本地生命周期 Hook 不自动运行于网页会话。

## [0.1.7] - 2026-10-30

### Changed — 全仓定位与评测对齐（[PR #2](https://github.com/oydodo/skills/pull/2)、[PR #3](https://github.com/oydodo/skills/pull/3)）

- 将根目录 README、`core/README.md`、`profiles/core.yaml` 及 Skill 元数据对齐为：**先辨识主要矛盾和主次关系，再检查可能改变判断的关键不确定性**。
- `philosophical-foundation` 的「执本」与核心 Skill 分工不再把“高影响、证据薄弱的假设”置于主要矛盾分析之前。
- 修订 `crux-first-reasoning/references/evaluation.md` 的案例、评分准则和说明：验证是否识别主导制约、说明次要因素、呈现决定性证据并帮助读者理解；旧评分须按新准则重新评估，不能直接比较。
- 保留历史测试日志作为历史事实，不因新方法论而追改过去记录。

## [0.1.6] - 2026-10-30

### Changed — Crux-First 的根本转向（[PR #1](https://github.com/oydodo/skills/pull/1)）

- **旧路径（不再作为首要方法）**：“先找后果重大但证据薄弱的假设，优先验证它。”
- **新路径（现行）**：明确用户目标与现实差距 → 识别当前主导矛盾 / 关键制约及主次结构 → 评估能改变判断的关键未知 → 用证据与关系解释结论及可执行含义。
- 主要矛盾是相对于**目标、阶段和证据**的主导制约，不等于最不确定的假设、最显眼的症状，也不必是唯一的根因。
- 对报告、审计、调研及复杂取舍，**解释“为什么它重要、为什么其他因素暂居次要”与结论同样重要**。简单任务不强制复杂分析。

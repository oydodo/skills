# Skills

**目标：用少量、边界明确的 Skill，让 Agent 更可靠地判断问题、选择方法并交付结果。**

**技能新增与升级的统一流程**：阅读 [Skill 生命周期 SOP](docs/skill-lifecycle.md)；主包只分发本仓自维护的 **18 项 Skill（`invocation: auto` 13 项 + `invocation: manual` 5 项）+ 1 份常驻 Soul**，外部原生插件与专项 Skill 统一记录在声明式清单 [`registry/external.yaml`](registry/external.yaml)（须用户确认后按端原生安装，不打入主包）；默认不安装、按需显式查阅的重型外部软件则收纳在手动目录 Skill [`skills/external-tools/`](skills/external-tools/SKILL.md)；具体版本与变更记录见 [CHANGELOG.md](CHANGELOG.md)。

**在本仓库干活**：先读 [AGENTS.md](AGENTS.md)，方向见 [PRODUCT.md](PRODUCT.md)。**版本变更**：见 [CHANGELOG.md](CHANGELOG.md)，它记录每一版改了什么、为什么改，并随 Plugin 一起分发。

这是一个面向 Codex、Claude Code、Pi 等编码 Agent 的 Skill 精选与管理仓库。我们关心的不是收集了多少技能，而是：当用户的判断或要求可能有误时，Agent 能否指出问题；当任务复杂时，能否抓住关键；当任务明确时，能否直接完成，而不是套用一整套无关流程。

## 为什么要这样组织

本机盘点曾发现 **80 个 Skill 目录**。它们来自不同上游，既有通用方法，也有工程专项和项目私有流程。如果不加筛选地全部作为默认工作集，就可能带来触发边界重叠、重复访谈、过度分析以及维护成本增加。与此同时，把第三方上游已有原生插件/分发的 Skill 通过 Git submodule 静态转包进主包，会丢失上游原生钩子/扩展能力、制造重复许可与升级摩擦。因此本仓采用**“纯自维护主包 + 外部声明清单”**切分：

- **Oydodo Soul（常驻底色）**：维护在 [`core/soul.md`](core/soul.md)（深度原典与反例按需查阅 [`docs/soul/README.md`](docs/soul/README.md)），融汇**毛泽东《矛盾论》《实践论》**、**老子《道德经》**、**约翰·霍兰德《涌现：从混沌到有序》**与语义/机制边界。它面向开局注入，不是按需 Skill，也不强迫每个任务输出哲学分析。
- **Independent Judgment（独立判断）**：用户可能误判事实，也可能把一种实现方式误当成唯一正确的方案。Agent 应基于证据判断，必要时建设性指出要求中的重大问题，而不是机械迎合；同时不为反对而反对，尊重用户充分知情后的合理选择。
- **Crux-First Reasoning（关键问题推理）**：复杂问题不缺现象和因素清单，缺的是剥掉表层惯例直抵底层物理、逻辑或组织根因（第一性原理、由表及里），并识别当前**起主导作用的矛盾及制约关系**。Agent 应先明确真实目标与现实差距，在剥除表象后定位当前阶段的主要矛盾与翻转条件，再识别可能改变判断的关键不确定性，并通过呈现关键证据与逻辑关系，引导用户理解问题本质、形成可行动的判断。

常驻 Soul 提供认识、实践校验、涌现与边界的总视角；独立判断约束**判断是否可靠**，关键问题推理负责**识别主要矛盾、辨析主次并解释关键判断依据**。其余能力按任务选取，不强制每次都经过澄清、分析、开发、审查、写作的完整流程。

## 单源正交架构（`registry/skills.yaml` + `core/soul.md`）

```mermaid
flowchart TD
    SOUL["`常驻底色 · core/soul.md
非机械问题先 use /crux-first-reasoning
（机械任务跳过 · 深读见 docs/soul/）`"]:::std

    subgraph AUTO["invocation: auto · 13 项（当前折叠描述 4,794c，无人工硬帽）"]
        direction TB
        D_COG["`cognition（5）
crux-first-reasoning · independent-judgment
design-principles · project-goals · interview-me`"]:::std
        D_INV["`investigation（3）
empirical-research · research · scout`"]:::std
        D_ENG["`engineering（1）
engineering-principles`"]:::std
        D_WRT["`writing（2）
crux-first-writing · direct-prose`"]:::std
        D_PRE["`presentation（1）
inline-visual`"]:::std
        D_OPS["`agent-ops（1）
subagent-delegation`"]:::std
        D_COG ~~~ D_ENG ~~~ D_PRE
        D_INV ~~~ D_WRT ~~~ D_OPS
    end

    subgraph MANUAL["invocation: manual · 5 项（显式手动调用）"]
        direction TB
        M_ENG["`engineering（2）
codegraph · external-tools`"]:::muted
        M_OPS["`agent-ops（3 · 含安全闸门）
context-audit · skill-composer
evolve-agent-rules`"]:::muted
        M_ENG ~~~ M_OPS
    end

    SOUL -->|"非机械/需判断"| D_COG
    D_COG -.->|"Step 3 证伪裁决"| D_INV
    AUTO -.->|"用户显式调用"| MANUAL

    classDef std fill:transparent,stroke:#64748b,stroke-width:1px
    classDef muted fill:transparent,stroke:#64748b,stroke-width:1px,stroke-dasharray:3 3
```

*本图仅呈现本仓 [`registry/skills.yaml`](registry/skills.yaml) 唯一正交模型（`invocation` 触发轴 × `domain` 职责域轴）：[`core/soul.md`](core/soul.md) 对非机械/需判断问题指向 `use /crux-first-reasoning`，后者在 Step 1/2/3 按具体缺口分别路由至 `project-goals` / `design-principles` / `empirical-research`（且须实际执行其 `SKILL.md` 并产出证据）；构建保留两项结构门禁（单源显隐式触发一致性 + 外部清单边界冲突）并输出真实 `auto` 描述字符统计（已移除 `12`/`4,000` 人造硬帽）。第三方外部原生插件与专项 Skill 仅在下方独立章节通过 [`registry/external.yaml`](registry/external.yaml) 声明。*

### 常驻 Soul 与两个判断核心如何配合

[`core/soul.md`](core/soul.md) 承载通用的认识论、实践校验、涌现视角与语义/机制边界（不包含个人输出风格等本机偏好）；它通过 Plugin `SessionStart` / `SubagentStart` Hook（本地）或全局指令文件挂载（`.agents/SOUL.md` / `core/soul.md`）生效，对非机械或需判断的问题提供轻量入口 `use /crux-first-reasoning`（简单事实、翻译或机械任务直接跳过，不套额外流程）。

[**independent-judgment**](skills/independent-judgment/SKILL.md) 适用于有实质判断的任务，包括用户明确要求执行、但所指定的方法可能违背其目标的情况。它负责识别事实错误、证据缺口、推理跳跃和价值分歧，并在必要时提出更合适的替代方案；它不要求每次都反驳用户。

[**crux-first-reasoning**](skills/crux-first-reasoning/SKILL.md) 用于需要从第一性原理（剥离表面症状与沿袭惯例、直抵物理/逻辑/组织根因）切入、判断主次并解释依据的复杂问题，包括根因诊断、战略判断、架构取舍，以及需要提炼关键问题的检查、调研和状态汇报。它在核心 3 步中按需路由三项专项子方法：Step 1 验收不清、疑似偏离用户原意或缺不回退护栏时 `use /project-goals`；Step 2 同类取舍反复冲突、两套合理方案打架或大改前需项目原则裁决时 `use /design-principles`；Step 3 面对高代价/难逆改动或未经实证的“更快/更好/该加 X”主张需做最便宜证伪与单字裁决时 `use /empirical-research`（要求经宿主机制或直读其 `SKILL.md` 实际执行并产出规定证据，不得仅口头点名）。简单事实、纯清单、翻译、文字润色与直接执行不需要启动它。

例如，用户说“接口变慢了，把数据库全部换掉”。前者提醒 Agent：**用户提出的解决办法尚未被证实**；后者围绕性能目标与当前调用链表现的差距，判断真正制约响应速度的环节。如果证据不足，再选择能区分数据库、业务服务等解释的检查，并说明为什么它最有判断价值。两者可配合，也可以独立使用。

### 其余十六项自维护专项与编排 Skill 为什么保留

| Skill | 解决的问题 | 何时调用 |
| --- | --- | --- |
| [`design-principles`](skills/design-principles/SKILL.md) | 同类取舍反复重演、两个合理方案打架或大改前缺少项目级裁决宪法，容易陷入空口号或反复询问 | **`cognition` · `auto`**：先读项目已有权威真源（`SOUL`/`Schema`/`PRODUCT.md`/`AGENTS.md`/`CHANGELOG`/历史与 Item），不盲建平行 `PRINCIPLES.md`；每次仅选 1–3 条本次实读的二选一裁决规则并说明改变了什么选择，按真实 `P<n>` 或 `file:line`/commit SHA 引用（与通用编码手艺 `engineering-principles` 和世界观 `core/soul.md` 分工）；跳过机械任务与无取舍争议任务 |
| [`project-goals`](skills/project-goals/SKILL.md) | 验收标准被定义、修改或不清楚时易暗中偏离用户原意、漏掉真实约束或缺少可核验验收方式 | **`cognition` · `auto`**：先查原始用户意图、`SOUL`/全局规则、`Git 历史`、实际现状/变更与已有目标/计划/测试真源，不盲建平行 `GOALS.md`；采用定性/定量双轨——必选“用户原意（优先逐字引用，转述须标 `[paraphrase]`；若实质缩小/替换/删除原意须先恢复对齐或确认，绝不直接施工）vs 验收并排对照 + 从真实原意/规则/现有行为提取不回退护栏（未建立如实注明，不现编）+ 可核验方法”，仅对真实可量化对象强制实测基线+目标+复现命令（绝不为定性任务造假 KPI）；跳过无验收变动的明确小修与简单问答 |
| [`empirical-research`](skills/empirical-research/SKILL.md) | 对高代价/难逆改动或未经实证的“更快/更好/该加 X”主张直接开工建设，浪费投入且老方案反复复燃 | **`investigation` · `auto`**：面向本项目原则与验收（直接读既有真源，不因缺 `PRINCIPLES.md`/`GOALS.md` 文件名拒绝裁决），把主张转成可证伪命题、预登记阈值并按 6 级最便宜证伪梯级从低到高执行，分离观察与解释并同步报护栏，开篇给单字裁决（`Adopt`/`Adapt`/`Reject`/`Ask`）并落盘（与外部一手调研 `research` 和模糊探路 `scout` 显式互排）；跳过便宜可逆小改 |
| [`interview-me`](skills/interview-me/SKILL.md) | 关键需求不明确，贸然执行容易理解错目标 | 缺失信息确实影响下一步或用户显式请求访谈时；压力测试已有计划时，若本机已装外部 `grilling` 则交接，否则直接批判检查 |
| [`scout`](skills/scout/SKILL.md) | 面对模糊、多轮问题容易过早切票或陷入迷雾，需要边探边收敛并在拍板后原地沉淀 | 多轮模糊问题探路、廓清范围与按需路由；明确小任务或单一访谈/调研不触发 |
| [`research`](skills/research/SKILL.md) | 基于一手资料开展外部调研与方案评估，等重记录正反两面证据（含否决理由、红线与盲区）并沉淀入库 | 需要外部工具、开源仓、规范或 API/文档的一手双面调研并沉淀入库时；针对本项目原则/验收的假设证伪与单字裁决交给 `empirical-research` |
| [`engineering-principles`](skills/engineering-principles/SKILL.md) | 写代码、定类型/数据结构/边界、重构、迁移或做幂等流程时，单轮省事会静默累积工程债，而机械全套套用又会拖慢交付 | **`engineering` · `auto`**：仅在非平凡编码、架构/数据/类型/边界设计、重构、API 迁移或幂等流程时自动触发，按需激活真正支配当前决策的 1–3 条跨仓通用软件工程启发（共 11 条，具体项目二选一取舍宪法交给 `design-principles`，行为测试与多原型探索交由外部 `tdd`/`prototype`）；跳过非编程任务与简单机械小改 |
| [`codegraph`](skills/codegraph/SKILL.md) | 从已有代码中追踪跨文件调用、影响范围和受影响测试 | **`engineering` · `manual`**（`disable-model-invocation: true` / `allow_implicit_invocation: false`）：本地 CodeGraph 索引和 CLI/MCP 可用时由用户显式调用开展复杂代码结构分析，环境不具备时降级为普通搜索 |
| [`external-tools`](skills/external-tools/SKILL.md) | 某些重型外部软件平时不该常装，将其用法边界与安装护栏统一收纳于单一目录（首批收录 `storytold/craft-anything`），避免每发现一个工具就多占一个主包 Skill 名额 | **`engineering` · `manual`**（`disable-model-invocation: true` / `allow_implicit_invocation: false`）：需要拆解/逆向观测网页、桌面应用、游戏或二进制行为时由用户显式调用查阅；始终先只读检测、经用户明确同意后再装或临时运行，严禁静默安装或挂成全局常驻 MCP |
| [`inline-visual`](skills/inline-visual/SKILL.md) | 向人讲清多维关系、架构边界、状态流转或多方案取舍时，纯文字墙难以扫读 | **`presentation` · `auto`**：面向人解释复杂结构与多方案对比时主动触发（默认原生 Mermaid，布局受限时退至紧凑非卡片静态 HTML）；跳过单点简答与 Agent 间 HTML 视图（Agent 间传递结构规格可直接发高密度 Mermaid 源码，日常短回执保持纯文本）；整页报告若装有外部 `visual-explainer` 则交接，否则直接输出静态 HTML 或结构化 Markdown |
| [`context-audit`](skills/context-audit/SKILL.md) | 只读审计仓库的 Agent 上下文与约束：去重盘点真源与被引用的非 `.md` 静态资产、揪出手工同步多源清单与边界/命名冲突，双向核验虚假弱检查、锁字面/代理测试与现实配置/`git log --stat` 漂移，按删/转检查/留三桶输出人工把关清单 | **`agent-ops` · `manual`**（`disable-model-invocation: true` / `allow_implicit_invocation: false`）；仅用户显式或定时调用，默认严格只读（不改动工作区与 `.git`），所有删改与新增检查须经人工确认 |
| [`subagent-delegation`](skills/subagent-delegation/SKILL.md) | 跨端通用子代理委派与提速准则：按实际阅读/检索工作量决定直办或并发派发，极简任务、短追问、已知小文件与奠基文档直接自主完成，同时防止只读检索子代理继承高思考主模型拖慢速度或主代理重读外包全文 | **`agent-ops` · `auto`**：仅在权衡重型/跨目录子代理委派、并行探索/核验或子代理选档时自动触发（极简任务/短追问/已知小文件/奠基文档跳过加载且不派子代理，写操作服从既有角色与授权规则）；三态选档（固定轻默认沿用 / 支持选档时显式降档如 Antigravity `flash`/`flash_lite` / 无选档或禁嵌套时不编造参数、走默认或就地完成）；严守 Coordinator 禁直写与实施授权双红线 |
| [`evolve-agent-rules`](skills/evolve-agent-rules/SKILL.md) | 修改 `AGENTS.md`、`SKILL.md`、`core/soul.md`、Hook、注册表覆盖或定时 Agent 提示词容易凭猜测加规则、混入业务 PR，或在人工小改单 Skill 时套用过重仪式 | **`agent-ops` · `manual`（安全闸门，默认停用自动触发）**（`disable-model-invocation: true` / `allow_implicit_invocation: false`）：仅在用户显式调用以治理 Agent 控制面行为变更时启动——人类当前会话率先发起且最终 diff 仅限单个仓内/普通 Skill 或单仓 `AGENTS.md` 时走**交互轻路径**（L1–L4）；无人值守/Agent 率先提议（即便人工后批“照办”）、边界不清或任一高影响面目标走**完整 5 步硬流程**（F1–F5）；指令写作工艺优先交接已安装的外部 `writing-for-agents`，未安装则按工艺原则就地完成；双轨禁自降级、禁代理测试、禁混入业务 PR、禁 AI 自合并/自推送 |
| [`skill-composer`](skills/skill-composer/SKILL.md) | 任务真正横跨 2 个及以上职责域或触及控制面治理时，按需串接最小技能链并明确交接与退出时机 | **`agent-ops` · `manual`**（`disable-model-invocation: true` / `allow_implicit_invocation: false`）：跨多域真实缺口或询问如何组合套件时由用户显式调用（3 步：只映射真实缺口 → 逐段执行并交接/把关 → 剩单技能立即退出，对可选外部 Skill 未装时就地完成）；跳过简单任务、单技能、`scout` 独立探路与独立 `evolve-agent-rules` |
| [`crux-first-writing`](skills/crux-first-writing/SKILL.md) | 讲“某样东西是什么”的文字只列它不是什么、或被逐句修成旧版的差分 | **`writing` · `auto`**：写或改定义、README 首页、文档小节、决策记录正文、代码注释时；先于其他写作 Skill |
| [`direct-prose`](skills/direct-prose/SKILL.md) | 中英文观点文、方法论长文、问题剖析、公开分享稿、演讲稿与决策备忘录容易堆砌官话、套话、AI 黑话或模仿腔 | **`writing` · `auto`**：需要鲜明立场与平实直白的中英文论证时；跳过剥离个人声音的受控技术英语、平稳内部中文工程方案、对象定义（先 `crux-first-writing`）与完整开发者文档 |

这十六项提供项目原则/验收/实证证伪闭环、基础软件工程工艺、专项方法、子代理委派与提速、按需外部软件感知、高风险控制面治理与跨层动态编排，不改变通用判断准则。

## 外部插件与专项 Skill（[`registry/external.yaml`](registry/external.yaml)）

第三方上游能力不再通过 Git submodule 静态打入 `oydodo-skills`，而是以声明式清单统一记录在 [`registry/external.yaml`](registry/external.yaml) 中，供本地 Agent 或维护者**在获得用户明确确认后**按端原生安装与校验：

- **核心外部项（`active`）**：
  - `DietrichGebert/ponytail`：全量原生插件（保留上游默认常驻行为，包含原生生命周期 Hook、命令与 Pi 扩展）。
  - `nicobailon/visual-explainer`：上游原生插件/Skill（负责 L2 独立整页 HTML 报告与演示文稿）。
  - `mattpocock/skills`：**仅限 7 个指定 Skill**（`grilling`、`domain-modeling`、`prototype`、`diagnosing-bugs`、`writing-for-agents`、`retro`、`tdd`（试装）），严禁整仓全装。
- **写作外部项（`active`）**：
  - `luoling8192/technical-writing`（`technical-writing`）、`jjsnack/technical-language-skill`（`technical-language`，原主包别名 `technical-english`）。
- **外部参照链接（`references`）**：
  - `deepseek-ai/deepseek-harness` 的 `.agents/skills/` 仅作普通参考链接保留，不再保留任何 Git submodule。

未安装外部清单中的任何一项，都不影响 18 项自维护主包独立运行。默认不装、显式手动查阅的重型外部软件不放进 `registry/external.yaml`，而是统一登记在 `invocation: manual` 目录 Skill [`skills/external-tools/`](skills/external-tools/SKILL.md)。

## 预期获得什么，以及目前做到哪里

这套组织方式希望产生三个效果：减少不必要的 Skill 触发和流程负担；让用户提出错误前提时，Agent 能保持独立判断；让复杂分析优先关注真正影响选择的因素，同时保持交付物对读者友好。

**这些是设计目标，不是已经验证的性能结论。** 目前主包维护 **1 份常驻 Soul**（[`core/soul.md`](core/soul.md)）+ **18 个自维护精选 Skill**（全仓零 Git submodule），另以 [`registry/external.yaml`](registry/external.yaml) 声明外部原生安装入口与普通参考链接。Skill 的版本管理不意味着它已在各客户端自动安装或每次被调用。后续检验以真实日常协作结果为主——看人工纠偏负担是否下降、老错是否不再重演，以及能否在基于证据独立质疑的同时不拖慢简单任务；同任务有/无对比和路由测试只作辅助诊断与防回归工具，不能代替日常结果。

## 仓库中的文件分别做什么

| 位置 | 作用 |
| --- | --- |
| [`core/`](core/) | 单源常驻 Soul（[`core/soul.md`](core/soul.md)）及 Plugin 可选 fail-open `SessionStart` / `SubagentStart` Hook（[`core/hooks.json`](core/hooks.json)） |
| [`docs/soul/`](docs/soul/README.md) | Soul 三大思想源流（《矛盾论》《实践论》《道德经》、霍兰德《涌现》与语义边界）按需深度参考 |
| [`skills/`](skills/) | 18 个自维护 Skill 的源码与评估用例 |
| [`registry/skills.yaml`](registry/skills.yaml) | 主包 18 个自维护精选 Skill 的唯一注册表 |
| [`registry/external.yaml`](registry/external.yaml) | 要装但不自维护的外部原生插件、指定第三方 Skill 与参考链接的声明式清单（不打入主包；须经用户确认后安装；默认不装的重型软件归 `skills/external-tools/`） |
| [`.agents/`](.agents/) | **Codex / Pi / DSH 原生扫描的优先入口**（含 `skills/`、`SOUL.md`、`SOURCES.md`、`CHANGELOG.md`），由构建脚本生成 |
| [`CHANGELOG.md`](CHANGELOG.md) | 每一版改了什么、为什么改；自动打包进 Plugin |
| [`AGENTS.md`](AGENTS.md) | 在本仓库干活的现行规矩，新会话的 Agent 先读 |
| [`PRODUCT.md`](PRODUCT.md) | 方向、取舍、不做什么和成功标准 |
| [`registry/pruning.md`](registry/pruning.md) | 取舍依据、主包/外部切分记录和可逆剪枝原则 |
| [`tests/`](tests/) | 机械构建/契约单测与待执行的手动行为验收案例 |

本仓库回答 **“为什么选择这些 Skill，以及它们应该在什么任务上发挥作用”**，并提供生成的原生 `.agents` 与 Plugin 安装包。代码仓库、安装到本机和运行时实际触发仍是不同的验收层级。

## Codex / Pi / DSH：优先使用通用 `.agents/skills/`

`registry/skills.yaml` 是主包唯一精选注册表；构建会将 **18 项自维护 Skill 及其关联参考资料**同时生成到根目录 `.agents/skills/<name>/SKILL.md` 和 ChatGPT/Claude Plugin，并将 [`core/soul.md`](core/soul.md) 同步镜像为 `.agents/SOUL.md`（不命名 `AGENTS.md`，避免覆盖用户个人全局配置）。不要另建 `.codex/skills`、`.pi/skills`、`.dsh/skills` 的同名副本。

- **使用本仓库作为工作目录**：Codex、Pi、DSH 可直接发现根目录 `.agents/skills/`；Pi 需要项目已信任，DSH 如存在同名 `.dsh/skills/`，其优先级更高。
- **让其他仓库使用**：从 [最新 Release](https://github.com/oydodo/skills/releases/latest) 下载 `oydodo-skills-agents.zip`，解压到目标项目根目录，得到 `.agents/skills/` 与 `.agents/SOUL.md`（连同来源记录与版本记录）。需要全局通用时解压到用户 Home，生成 `~/.agents/skills/` 与 `~/.agents/SOUL.md`。**注意**：客户端不会自动加载名为 `SOUL.md` 的文件，本地常驻需将其挂载到对应客户端的全局指令入口（详见 [分发指南](docs/distribution.md)）。覆盖已有同名 Skill 前应备份并检查冲突。
- **Pi 支持 Package 批量更新**：本仓库根目录 `package.json` 指向同一套 `.agents/skills`，执行 `pi install git:github.com/oydodo/skills` 安装 18 项自维护主包，再用 `pi update --extensions` 批量升级。纯 `pi update` 只更新 Pi 本体，不更新 Packages。为跟随 main，不要在安装地址附加固定 tag/commit。
- **Codex 原生与 Plugin 各有侧重**：项目内原生发现优先用 `.agents`；跨项目统一安装/更新、按需启用可信 Hook 时，Codex Plugin 管理更方便。**同一环境不要同时加载原生 Skill 与 Plugin 中的同名 Skill**，避免重复路由。
- **升级**：合并到 `main` 后 GitHub 自动发布三份 ZIP；本机原生 Skill 不会因发布而自动更新，需要重新拉取或部署。网页 Marketplace 同步另行验收。

完整操作及三端差异见 [分发指南](docs/distribution.md)。

## 一次安装 18 个自维护 Skill：ChatGPT / Claude Plugin

**本地 Agent 常驻 Soul（可选 Hook）**：[`core/soul.md`](core/soul.md) 维护三源融合的精炼常驻底色，并附深度思想源流与两个判断 Skill 的相对路径及 GitHub 链接。发布工具将其与 [`core/hooks.json`](core/hooks.json) 一起打包；在支持 `SessionStart` / `SubagentStart` Hook 的 Codex/Claude Code 本地运行时，安装 Plugin 并按需信任 Hook 后，于主会话启动/恢复/清除/压缩/分叉以及子 Agent 启动时注入（`SubagentStart` 输出 Claude Code 与 Codex 共用的 `hookSpecificOutput.additionalContext` JSON）。缺失规则文件时静默跳过，不阻断会话或子 Agent 启动。**Web Plugin 不执行本地 Hook，需要开局注入时可手动将 `core/soul.md` 贴入 Project / Custom Instructions。**

ChatGPT 的单个 Skill 上传入口不能直接识别包含多个 Skill 的仓库；为保留独立触发并免去手工逐个上传，本仓库提供 [oydodo Skills Plugin](plugins/oydodo-skills/README.md)：一个 Plugin 内打包 **18 个独立的自维护 Skill**（加一份常驻 Soul），通过 [GitHub Marketplace](.agents/plugins/marketplace.json) 分发，不合并成“万能 Skill”。

**可视化分工**：日常面向人解释架构边界、时序/状态流转或多方案取舍使用 [`inline-visual`](skills/inline-visual/SKILL.md)（默认原生 Mermaid，必要时用 ≤150 行零 SVG 非卡片静态 HTML；跳过单点简答与 Agent 间 HTML 视图，Agent 间传递结构规格可直接发高密度 Mermaid 源码，日常短回执保持纯文本）；独立整页报告或演示文稿若本机安装了外部 `visual-explainer`（见 [`registry/external.yaml`](registry/external.yaml)）则交接，否则直接生成干净的静态 HTML 或结构化 Markdown（不声称生成了未创建的文件）。

**显式调用边界与单源结构校验**：主包 5 项 `invocation: manual` Skill（`context-audit`、`skill-composer`、`evolve-agent-rules`、`codegraph`、`external-tools`）以 [`registry/skills.yaml`](registry/skills.yaml) 为唯一真源，`build_plugins.py --check` 与单测强制校验其 `SKILL.md` 的 `disable-model-invocation: true` 与 `agents/openai.yaml` 的 `policy.allow_implicit_invocation: false` 严格一致——仅通过显式手动调用触发；同时校验与 `registry/external.yaml` 的名称/别名/已声明重叠边界，并输出 13 项 `invocation: auto` 的真实折叠描述总字符统计（已移除 `12`/`4,000` 人造硬帽）；ChatGPT/Claude Web 的实际触发仍须分别验证。

**CodeGraph 与外部重型软件目录均不自动安装**：[`codegraph`](skills/codegraph/SKILL.md) 只教 Agent 在显式调用且环境可用时使用 [CodeGraph CLI/MCP](https://github.com/colbymchenry/codegraph)，不会自动安装程序、连接 MCP 或创建本地索引；[`external-tools`](skills/external-tools/SKILL.md) 收录默认不装、按需显式查阅的外部重型软件（首批收录 `storytold/craft-anything`），绝不静默安装或将其重型 MCP 挂成全局常驻；Web 对话均不能据此访问本地仓库或软件。

在支持 Plugin Marketplace 的 ChatGPT 桌面版 / Codex 环境运行：

```bash
codex plugin marketplace add oydodo/skills
codex plugin add oydodo-skills@oydodo
```

首次添加来源后仅需安装一个 Plugin。**2026-10-29 已在 Mac 上验证旧版 8 Skill 插件的 CLI 安装**；桌面新会话的自动触发仍待实测，详见[安装验收记录](tests/chatgpt-plugin-install-2026-10-29.md)。重启 ChatGPT 桌面版并在新会话验证。如果需要 ChatGPT Web/iOS，可由工作区管理员通过 [Admin → Plugins → Import marketplace](https://learn.chatgpt.com/docs/enterprise/plugin-management) 导入同一 GitHub 仓库，并对相关角色设置 Installed。ChatGPT Web 端曾有导入记录，但最新版本是否同步仍需以后台同步记录为准。来源记录见 [来源与改动](plugins/oydodo-skills/SOURCES.md)。

## 统一自动构建与发布（ChatGPT + Claude）

**唯一维护入口**：自维护 Skill 修改 `skills/`；主包精选清单修改 `registry/skills.yaml`；外部原生插件与专项 Skill 清单修改 `registry/external.yaml`（源头与生成目录边界见 [AGENTS.md](AGENTS.md)）。

推送到 `main` 后，[发布流水线](.github/workflows/publish-plugins.yml)自动生成统一 Skill 树，更新 `.agents/skills/` 与两个 Plugin、校验版本并发布 [通用 Agents / ChatGPT / Claude 三份 ZIP](https://github.com/oydodo/skills/releases/latest)。

- **ChatGPT Web**：已导入的 GitHub Marketplace 可同步 `main` 的新版本，受平台同步和审批策略影响。
- **Claude Web 个人账户**：优先在 Customize → Plugins → Add → Add marketplace → Add from a repository 中导入 `oydodo/skills`，统一使用 GitHub Marketplace；如入口不可用再上传 Claude ZIP。GitHub 仓库同步受平台策略影响，个人账户是否每次推送后自动刷新尚待实测。
- **Claude 团队工作区**：若需 GitHub 自动同步，应另配符合要求的私有 Marketplace 镜像；当前未配置。

操作说明见 [分发与发布指南](docs/distribution.md)。

# Skills

**目标：用少量、边界明确的 Skill，让 Agent 更可靠地判断问题、选择方法并交付结果。**

**技能新增与升级的统一流程**：阅读 [Skill 生命周期 SOP](docs/skill-lifecycle.md)，第三方来源固定提交并经评审升级；具体版本与变更记录见 [CHANGELOG.md](CHANGELOG.md)。

**在本仓库干活**：先读 [AGENTS.md](AGENTS.md)，方向见 [PRODUCT.md](PRODUCT.md)。**版本变更**：见 [CHANGELOG.md](CHANGELOG.md)，它记录每一版改了什么、为什么改，并随 Plugin 一起分发。

这是一个面向 Codex、Claude Code、Pi 等编码 Agent 的 Skill 精选与管理仓库。我们关心的不是收集了多少技能，而是：当用户的判断或要求可能有误时，Agent 能否指出问题；当任务复杂时，能否抓住关键；当任务明确时，能否直接完成，而不是套用一整套无关流程。

## 为什么要这样组织

本机盘点曾发现 **80 个 Skill 目录**。它们来自不同上游，既有通用方法，也有工程专项和项目私有流程。如果不加筛选地全部作为默认工作集，就可能带来触发边界重叠、重复访谈、过度分析以及维护成本增加。更多 Skill 不等于更好的工作结果。

当前采用 **一份常驻 Soul + 两个按需判断核心** 的结构：

- **Oydodo Soul（常驻底色）**：维护在 [`core/soul.md`](core/soul.md)（深度原典与反例按需查阅 [`docs/soul/README.md`](docs/soul/README.md)），融汇**毛泽东《矛盾论》《实践论》**、**老子《道德经》**、**约翰·霍兰德《涌现：从混沌到有序》**与语义/机制边界。它面向开局注入，不是按需 Skill，也不强迫每个任务输出哲学分析。

- **Independent Judgment（独立判断）**：用户可能误判事实，也可能把一种实现方式误当成唯一正确的方案。Agent 应基于证据判断，必要时建设性指出要求中的重大问题，而不是机械迎合；同时不为反对而反对，尊重用户充分知情后的合理选择。
- **Crux-First Reasoning（关键问题推理）**：复杂问题不缺现象和因素清单，缺的是剥掉表层惯例直抵底层物理、逻辑或组织根因（第一性原理、由表及里），并识别当前**起主导作用的矛盾及制约关系**。Agent 应先明确真实目标与现实差距，在剥除表象后定位当前阶段的主要矛盾与翻转条件，再识别可能改变判断的关键不确定性，并通过呈现关键证据与逻辑关系，引导用户理解问题本质、形成可行动的判断。

常驻 Soul 提供认识、实践校验、涌现与边界的总视角；独立判断约束**判断是否可靠**，关键问题推理负责**识别主要矛盾、辨析主次并解释关键判断依据**。其余能力按任务选取，不强制每次都经过澄清、分析、开发、审查、写作的完整流程。

## 怎么组织：常驻底色与按需 Skill 分离

```mermaid
flowchart TB
    SOUL["常驻底色 · core/soul.md（三源融合，非 Skill）"]
    ROOT["精选工作集 · 23 个独立 Skill（三层积木组合）"]

    SOUL -. "按需深入" .-> DOCS["docs/soul/（深度源流与反例）"]
    ROOT --> COMP["Tier 3 · 动态元编排（跨层按需组合）"]
    ROOT --> PIPE["Tier 2 · 中层硬流程（高风险控制面治理）"]
    ROOT --> ATOM["Tier 1 · 21 个原子积木"]

    COMP --> SCMP["skill-composer"]
    PIPE --> EAR["evolve-agent-rules"]

    ATOM --> L0J["L1 · 判断准则"]
    ATOM --> L1["L2 · 理解与分析"]
    ATOM --> INVEST["L3 · 探路、调研与原型"]
    ATOM --> L2C["L4a · 编码与故障诊断"]
    ATOM --> L2W["L4b · 技术表达"]
    ATOM --> VIS["L4c · 可视化汇报"]
    ATOM --> L2Q["L4d · Agent 质量与审计"]

    L0J --> IJ["independent-judgment"]
    L1 --> CR["crux-first-reasoning"]
    L1 --> IM["interview-me"]
    L1 --> GR["grilling"]
    L1 --> DM["domain-modeling"]
    INVEST --> SC["scout"]
    INVEST --> RS["research"]
    INVEST --> PR["prototype"]
    L2C --> PT["ponytail"]
    L2C --> CG["codegraph"]
    L2C --> DB["diagnosing-bugs"]
    L2Q --> WFA["writing-for-agents"]
    L2Q --> RT["retro"]
    L2Q --> CA["context-audit"]
    L2W --> CW["crux-first-writing"]
    L2W --> DP["direct-prose"]
    L2W --> TW["technical-writing"]
    L2W --> TD["technical-documentation"]
    L2W --> TE["technical-english"]
    VIS --> IV["inline-visual"]
    VIS --> VE["visual-explainer"]

    classDef core stroke:#2563eb,stroke-width:2px
    class SOUL,IJ,CR core
```

*蓝色边框为常驻 Soul 与两个按需判断核心。23 个 Skill 按“Tier 1 原子积木（21）+ Tier 2 中层硬流程（`evolve-agent-rules`）+ Tier 3 动态元编排（`skill-composer`）”三层组织；单技能与简单任务仍直接触发对应 Skill 或直出，不强制经过编排层。*

### 常驻 Soul 与两个判断核心如何配合

[`core/soul.md`](core/soul.md) 承载通用的认识论、实践校验、涌现视角与语义/机制边界（不包含个人输出风格等本机偏好）；它通过 Plugin `SessionStart` Hook（本地）或全局指令文件挂载（`.agents/SOUL.md` / `core/soul.md`）生效，不强制编排任何 Skill。

[**independent-judgment**](skills/independent-judgment/SKILL.md) 适用于有实质判断的任务，包括用户明确要求执行、但所指定的方法可能违背其目标的情况。它负责识别事实错误、证据缺口、推理跳跃和价值分歧，并在必要时提出更合适的替代方案；它不要求每次都反驳用户。

[**crux-first-reasoning**](skills/crux-first-reasoning/SKILL.md) 用于需要从第一性原理（剥离表面症状与沿袭惯例、直抵物理/逻辑/组织根因）切入、判断主次并解释依据的复杂问题，包括根因诊断、战略判断、架构取舍，以及需要提炼关键问题的检查、调研和状态汇报。它先把惯例与类比剥回当前阶段的真实约束，识别起主导作用的矛盾与翻转条件（不把第一性原理做成盲目推倒重写），再针对可能改变判断或行动的关键不确定性选择验证方法，并帮助读者理解判断如何成立。简单事实、纯清单、翻译、文字润色与直接执行不需要启动它。

例如，用户说“接口变慢了，把数据库全部换掉”。前者提醒 Agent：**用户提出的解决办法尚未被证实**；后者围绕性能目标与当前调用链表现的差距，判断真正制约响应速度的环节。如果证据不足，再选择能区分数据库、业务服务等解释的检查，并说明为什么它最有判断价值。两者可配合，也可以独立使用。

### 二十一个专项与编排 Skill 为什么保留

| Skill | 解决的问题 | 何时调用 |
| --- | --- | --- |
| [`interview-me`](skills/interview-me/SKILL.md) | 关键需求不明确，贸然执行容易理解错目标 | 缺失信息确实影响下一步或用户显式请求访谈时；压力测试已有计划归 `grilling` |
| `grilling` | 需要系统性挑战已有观点或方案 | 用户明确要求压力测试时 |
| `domain-modeling` | 统一领域术语、模型边界和 ADR 决策依据 | 主动设计领域模型时 |
| [`scout`](skills/scout/SKILL.md) | 面对模糊、多轮问题容易过早切票或陷入迷雾，需要边探边收敛并在拍板后原地沉淀 | 多轮模糊问题探路、廓清范围与按需路由；明确小任务或单一访谈/压测不触发 |
| [`research`](skills/research/SKILL.md) | 基于一手资料开展调研与外部方案评估，等重记录正反两面证据（含否决理由、红线与盲区）并沉淀入库 | 需要一手事实调研、外部工具/模式评估或持久化研究记录时 |
| `prototype` | 用低成本、可丢弃的逻辑或 UI 原型验证设计选项 | 决策需要可交互原型时 |
| `ponytail` | 工程实现容易引入不必要的复杂性 | 编码时追求最小但完整的实现 |
| [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md) | 难以复现的故障或性能回归，需要可验证反馈闭环 | 复杂 Bug、间歇性失败及根因追查；普通小修不强制触发 |
| [`codegraph`](skills/codegraph/SKILL.md) | 从已有代码中追踪跨文件调用、影响范围和受影响测试 | 本地 CodeGraph 索引和 CLI/MCP 可用时，开展复杂代码结构分析；环境不具备时降级 |
| [`inline-visual`](skills/inline-visual/SKILL.md) | 向人讲清多维关系、架构边界、状态流转或多方案取舍时，纯文字墙难以扫读 | 面向人解释复杂结构与多方案对比时主动触发（默认原生 Mermaid，布局受限时退至紧凑非卡片静态 HTML）；跳过单点简答与所有 Agent 间通信 |
| [`visual-explainer`](https://github.com/nicobailon/visual-explainer) | 将分析、架构、进展、审查结论变成直观的图示和 HTML 页面 | 明确要求视觉化或视觉形式有显著价值，并具备合适的输出能力时 |
| [`writing-for-agents`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) | 优化 Agent 指令的按需加载、完成标准与无效规则（单篇写作工艺） | 独立润色/审查 SKILL.md、AGENTS.md、CLAUDE.md，或被 `evolve-agent-rules` 第 2 步调用；端到端控制面行为变更归 `evolve-agent-rules` |
| [`retro`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) | 从真实开发会话中改进导航、自动检查和 Agent 工作环境 | **用户显式提出会话复盘**时使用；不自动运行 |
| [`context-audit`](skills/context-audit/SKILL.md) | 跨仓盘点 Agent 可读散文、将机械规则转为 lint/类型/测试，并通过预注册盲评 A/B/C 消融（Mode 2a）或轻量单改动盲检（Mode 2b，强制负控 + 去考试化）实证留存散文价值 | **仅用户显式或定时调用**（`evolve-agent-rules` 第 4 步需要 Mode 2b 时须由用户显式授权或触发，不静默自动调用）；定时运行严格只读，删改需人工确认 |
| [`evolve-agent-rules`](skills/evolve-agent-rules/SKILL.md) | 修改 `AGENTS.md`、`SKILL.md`、`core/soul.md`、Hook、注册表覆盖或定时 Agent 提示词容易凭猜测加规则、混入业务 PR，或在人工小改单 Skill 时套用过重仪式 | **中层双轨治理**：仅在创建或修改 Agent 控制面行为时触发——人类当前会话率先发起且最终 diff 仅限单个仓内/普通 Skill 或单仓 `AGENTS.md` 时走**交互轻路径**（分诊/代码下沉退出 → 隔离起草 + `writing-for-agents` → 按需 1 轮快审 → 纯文本精简 Human Decision Gate 含净 diff、3 行摘要与成比例核查或 `unverified` 声明）；无人值守/Agent 率先提议（即便人工后批“照办”）、边界不清或任一高影响面目标（`core/soul.md`、全局用户指令、共享协调/治理/路由/判断 Skill、`core/hooks.json`、`registry/skills.yaml` 覆盖、定时提示词、跨 Skill/跨仓改动）走**完整 5 步硬流程**；双轨禁自降级、禁代理测试、禁混入业务 PR、禁 AI 自合并/自推送；跳过纯错别字/断链、普通代码与有效行为不变的纯措辞润色 |
| [`skill-composer`](skills/skill-composer/SKILL.md) | 任务真正横跨 2 个及以上能力层或触及中层硬流程时，按需串接最小技能链并明确交接与退出时机 | **顶层动态元编排**：仅当请求跨越多层真实缺口或用户显式询问如何组合套件时触发（3 步：只映射真实缺口 → 逐段执行并交接/把关 → 剩单技能立即退出，绝不内联正文或造重型引擎）；跳过简单任务、单技能、`scout` 独立探路与独立 `evolve-agent-rules` |
| [`crux-first-writing`](skills/crux-first-writing/SKILL.md) | 讲“某样东西是什么”的文字只列它不是什么、或被逐句修成旧版的差分 | 写或改定义、README 首页、文档小节、决策记录正文、代码注释时；先于其他写作 Skill |
| [`direct-prose`](skills/direct-prose/SKILL.md) | 中英文观点文、方法论长文、问题剖析、公开分享稿、演讲稿与决策备忘录容易堆砌官话、套话、AI 黑话或模仿腔 | 需要鲜明立场与平实直白的中英文论证时；跳过剥离个人声音的受控技术英语（`technical-english`）、平稳内部中文工程方案（`technical-writing`）与对象定义（先 `crux-first-writing`） |
| `technical-writing` | 内部中文技术方案与评审稿有结论却缺少背景、证据和设计依据 | 写平稳、克制的内部技术设计文档、RFC、架构说明与评审材料时；有鲜明立场的中英文观点文/剖析稿转 `direct-prose` |
| `technical-documentation` | 开发文档难以帮助读者理解或完成任务 | README、API 文档、教程等开发者文档 |
| `technical-english` | 英文技术文案（README 措辞、PR 说明、报错文案、发布说明与待翻译英文源稿）含糊、冗长或夹杂 AI 套话 | 需要剥离个人声音的受控 ASD-STE100 技术英语改写时；带立场的英文评论/长文转 `direct-prose` |

这二十一项提供专项方法、高风险控制面治理与跨层动态编排，不改变通用判断准则。例如写一篇已有明确事实依据的 README，可以直接使用文档写作能力，不必先启动访谈、探路、编排或复杂推理。

## 怎么筛选，而不是继续堆积

一个 Skill 进入精选清单，应当满足三个条件：有**独特且重复出现**的用途，触发边界明确，以及相较于不加载该 Skill 有可以检验的价值。我们不按上游仓库整体引入，也不因为一个流程看起来专业就默认启用。

`code-review`、`tdd`、`wayfinder` 等专项 Skill 仍在未选/候选清单中。来自 Matt 的 `grilling`、`domain-modeling`、`prototype`、`writing-for-agents`、`diagnosing-bugs`、`retro` 共 6 项均从固定版本的 Submodule 构建，不复制或修改正文；`scout` 为本仓自研无 Tracker 轻探路 Skill，`research` 与 `interview-me` 均已升格为仓库自维护 Skill（`skills/research/`、`skills/interview-me/`）。

## 预期获得什么，以及目前做到哪里

这套组织方式希望产生三个效果：减少不必要的 Skill 触发和流程负担；让用户提出错误前提时，Agent 能保持独立判断；让复杂分析优先关注真正影响选择的因素，同时保持交付物对读者友好。

**这些是设计目标，不是已经验证的性能结论。** 目前维护 **1 份常驻 Soul**（[`core/soul.md`](core/soul.md)）+ **23 个独立精选 Skill**：其中 11 个来自固定版本上游来源（6 个固定 Git Submodule），另有 12 个自维护 Skill（2 个自研判断核心、1 个自维护需求访谈 Skill `interview-me`、1 个自研轻探路 Skill `scout`、1 个自维护调研 Skill `research`、2 个自研写作 Skill `crux-first-writing` 与 `direct-prose`、1 个自研轻量内联图 Skill `inline-visual`、1 个开源工具适配 Skill `codegraph`、1 个自研显式调用上下文审计 Skill `context-audit`、1 个中层控制面变更治理硬流程 `evolve-agent-rules` 与 1 个顶层动态元编排 Skill `skill-composer`）。原有 **80 个本机目录尚未停用或删除**；Skill 的版本管理也不意味着它已在各客户端自动安装或每次被调用。后续检验以真实日常协作结果为主——看人工纠偏负担是否下降、老错是否不再重演，以及能否在基于证据独立质疑的同时不拖慢简单任务；同任务有/无对比和路由测试只作辅助诊断与防回归工具，用来排查加载、触发或方法问题，不能代替日常结果。

## 仓库中的文件分别做什么

| 位置 | 作用 |
| --- | --- |
| [`core/`](core/) | 单源常驻 Soul（[`core/soul.md`](core/soul.md)）及 Plugin 可选 fail-open `SessionStart` Hook（[`core/hooks.json`](core/hooks.json)） |
| [`docs/soul/`](docs/soul/README.md) | Soul 三大思想源流（《矛盾论》《实践论》《道德经》、霍兰德《涌现》与语义边界）按需深度参考 |
| [`skills/`](skills/) | 维护两个自研判断核心、`interview-me`、`scout`、`research`、`crux-first-writing`、`direct-prose`、`inline-visual`、CodeGraph 工具适配、`context-audit`、`evolve-agent-rules` 与 `skill-composer` 共 12 个 Skill 的正文与测试 |
| [`upstream/`](upstream/) | 通过 Git submodule 固定第三方来源；**来源库不等于全量启用** |
| [`registry/skills.yaml`](registry/skills.yaml) | 当前 23 个精选 Skill 的唯一注册表及来源路径 |
| [`.agents/`](.agents/) | **Codex / Pi / DSH 原生扫描的优先入口**（含 `skills/`、`SOUL.md`、`licenses/`），由构建脚本生成 |
| [`registry/curation.yaml`](registry/curation.yaml) | 全部盘点对象的精选、未选中、项目专用等状态 |
| [`profiles/core.yaml`](profiles/core.yaml) | 目标角色与触发条件；**不是客户端自动生效的配置** |
| [`CHANGELOG.md`](CHANGELOG.md) | 每一版改了什么、为什么改；自动打包进 Plugin |
| [`AGENTS.md`](AGENTS.md) | 在本仓库干活的现行规矩，新会话的 Agent 先读 |
| [`PRODUCT.md`](PRODUCT.md) | 方向、取舍、不做什么和成功标准 |
| [`registry/pruning.md`](registry/pruning.md) | 取舍依据、未选中项和可逆剪枝原则 |
| [`tests/`](tests/) | 待执行的行为验收与 A/B 测试案例 |

本仓库回答 **“为什么选择这些 Skill，以及它们应该在什么任务上发挥作用”**，并提供生成的原生 `.agents` 与 Plugin 安装包。代码仓库、安装到本机和运行时实际触发仍是不同的验收层级。

## Codex / Pi / DSH：优先使用通用 `.agents/skills/`

`registry/skills.yaml` 是唯一精选注册表；构建会将 **23 项 Skill、关联参考资料和脚本**同时生成到根目录 `.agents/skills/<name>/SKILL.md` 和 ChatGPT/Claude Plugin，并将 [`core/soul.md`](core/soul.md) 同步镜像为 `.agents/SOUL.md`（不命名 `AGENTS.md`，避免覆盖用户个人全局配置）。不要另建 `.codex/skills`、`.pi/skills`、`.dsh/skills` 的同名副本。

- **使用本仓库作为工作目录**：Codex、Pi、DSH 可直接发现根目录 `.agents/skills/`；Pi 需要项目已信任，DSH 如存在同名 `.dsh/skills/`，其优先级更高。
- **让其他仓库使用**：从 [最新 Release](https://github.com/oydodo/skills/releases/latest) 下载 `oydodo-skills-agents.zip`，解压到目标项目根目录，得到 `.agents/skills/` 与 `.agents/SOUL.md`（连同第三方许可和版本记录）。需要全局通用时解压到用户 Home，生成 `~/.agents/skills/` 与 `~/.agents/SOUL.md`。**注意**：客户端不会自动加载名为 `SOUL.md` 的文件，本地常驻需将其挂载到对应客户端的全局指令入口（详见 [分发指南](docs/distribution.md)）。覆盖已有同名 Skill 前应备份并检查冲突。
- **Pi 支持 Package 批量更新**：本仓库根目录 `package.json` 指向同一套 `.agents/skills`，执行 `pi install git:github.com/oydodo/skills` 安装整个精选集，再用 `pi update --extensions` 批量升级。纯 `pi update` 只更新 Pi 本体，不更新 Packages。为跟随 main，不要在安装地址附加固定 tag/commit。
- **Codex 原生与 Plugin 各有侧重**：项目内原生发现优先用 `.agents`；跨项目统一安装/更新、按需启用可信 Hook 时，Codex Plugin 管理更方便。**同一环境不要同时加载原生 Skill 与 Plugin 中的同名 Skill**，避免重复路由。
- **升级**：上游由 Dependabot 检测并提交 PR，合并后 GitHub 同时发布三份 ZIP；本机原生 Skill 不会因发布而自动更新，需要重新拉取或部署。网页 Marketplace 同步另行验收。

完整操作及三端差异见 [分发指南](docs/distribution.md)。

## 一次安装 23 个 Skill：ChatGPT / Claude Plugin

**本地 Agent 常驻 Soul（可选 Hook）**：[`core/soul.md`](core/soul.md) 维护三源融合的精炼常驻底色，并附深度思想源流与两个判断 Skill 的相对路径及 GitHub 链接。发布工具将其与 [`core/hooks.json`](core/hooks.json) 一起打包；在支持 SessionStart Hook 的 Codex/Claude Code 本地运行时，安装 Plugin 并按需信任 Hook 后，于启动、恢复、清除、压缩或分叉时注入。缺失规则文件时静默跳过，不阻断会话。**Web Plugin 不执行本地 Hook，需要开局注入时可手动将 `core/soul.md` 贴入 Project / Custom Instructions。**


ChatGPT 的单个 Skill 上传入口不能直接识别包含多个 Skill 的仓库；为保留独立触发并免去 23 次手工上传，本仓库提供 [oydodo Skills Plugin](plugins/oydodo-skills/README.md)：一个 Plugin 内打包 **23 个独立的 Skill**（加一份常驻 Soul），通过 [GitHub Marketplace](.agents/plugins/marketplace.json) 分发，不合并成“万能 Skill”。

**可视化分工**：日常面向人解释架构边界、时序/状态流转或多方案取舍使用 [`inline-visual`](skills/inline-visual/SKILL.md)（默认原生 Mermaid，必要时用 ≤150 行零 SVG 非卡片静态 HTML；严格跳过单点简答和 Agent 间通信）；独立整页报告或演示文稿交由 `visual-explainer`（复用 MIT 开源 HTML 图示与报表能力，不作为全局 Hook；浏览器/文件能力不可用时退回平台原生图表或文字说明，不声称生成了本地 HTML）。

**显式调用边界**：`retro` 与 `context-audit` 的 Claude `disable-model-invocation: true` 会在构建时保留，并同步保证 Codex 侧 `agents/openai.yaml` 的 `allow_implicit_invocation: false`；ChatGPT/Claude Web 的实际触发仍须分别验证。

**CodeGraph 单独安装**：Skill 只教 Agent 在可用时使用 [CodeGraph CLI/MCP](https://github.com/colbymchenry/codegraph)，不会自动安装程序、连接 MCP 或创建本地索引；Web 对话不能据此访问本地仓库。

在支持 Plugin Marketplace 的 ChatGPT 桌面版 / Codex 环境运行：

```bash
codex plugin marketplace add oydodo/skills
codex plugin add oydodo-skills@oydodo
```

首次添加来源后仅需安装一个 Plugin。**2026-10-29 已在 Mac 上验证旧版 8 Skill 插件的 CLI 安装**；桌面新会话的自动触发仍待实测，详见[安装验收记录](tests/chatgpt-plugin-install-2026-10-29.md)。重启 ChatGPT 桌面版并在新会话验证。**Mac 本地 CLI 安装已验证**；如果需要 ChatGPT Web/iOS，可由工作区管理员通过 [Admin → Plugins → Import marketplace](https://learn.chatgpt.com/docs/enterprise/plugin-management) 导入同一 GitHub 仓库，并对相关角色设置 Installed。ChatGPT Web 端曾有导入记录，但最新版本是否同步仍需以后台同步记录为准。第三方固定版本、有限触发描述适配和许可见 [来源与改动](plugins/oydodo-skills/SOURCES.md)。

## 统一自动构建与发布（ChatGPT + Claude）

**唯一维护入口**：自研 Skill 修改 `skills/`；第三方升级调整 `upstream/` 的 Git submodule 固定提交；精选清单与触发描述修改 `registry/skills.yaml`（源头与生成目录边界见 [AGENTS.md](AGENTS.md)）。

推送到 `main` 后，[发布流水线](.github/workflows/publish-plugins.yml)自动生成统一 Skill 树，更新 `.agents/skills/` 与两个 Plugin、保存第三方许可证、校验版本并发布 [通用 Agents / ChatGPT / Claude 三份 ZIP](https://github.com/oydodo/skills/releases/latest)。

- **ChatGPT Web**：已导入的 GitHub Marketplace 可同步 `main` 的新版本，受平台同步和审批策略影响。
- **Claude Web 个人账户**：优先在 Customize → Plugins → Add → Add marketplace → Add from a repository 中导入 `oydodo/skills`，统一使用 GitHub Marketplace；如入口不可用再上传 Claude ZIP。GitHub 仓库同步受平台策略影响，个人账户是否每次推送后自动刷新尚待实测。
- **Claude 团队工作区**：若需 GitHub 自动同步，应另配符合要求的私有 Marketplace 镜像；当前未配置。

操作说明见 [分发与发布指南](docs/distribution.md)。

# 自维护 Skill

本目录是本仓库自己维护的 **15 个 Skill** 的源码，以 [`registry/skills.yaml`](../registry/skills.yaml) 为唯一正交分类真源（`invocation` 触发轴 × `domain` 职责域轴 + `auto_budget` 物理硬帽 `<= 12` 项 / `<= 4,000` 字符）：
- **`invocation: auto`（10 / 12 席，当前 3,271 / 4,000c）**：
  - `cognition`（3）：`independent-judgment`、`crux-first-reasoning`、`interview-me`
  - `investigation`（2）：`scout`、`research`
  - `engineering`（1）：`engineering-principles`
  - `writing`（2）：`crux-first-writing`、`direct-prose`
  - `presentation`（1）：`inline-visual`
  - `agent-ops`（1）：`subagent-delegation`
- **`invocation: manual`（5 项，不计入 `auto` 描述上下文预算，`disable-model-invocation: true` / `allow_implicit_invocation: false`）**：
  - `engineering`（2）：`codegraph`、`external-tools`
  - `agent-ops`（3）：`context-audit`、`skill-composer`、`evolve-agent-rules`（安全闸门，默认停用自动触发）

原 `philosophical-foundation` 已从按需 Skill 退役，升格为单源常驻 Soul（[`core/soul.md`](../core/soul.md)，深度思想源流见 [`docs/soul/README.md`](../docs/soul/README.md)）。

`crux-first-writing` 是 `crux-first-reasoning` 在写作上的对应：后者围绕主要矛盾组织判断，前者围绕对象的本质组织讲“它是什么”的文字，每次修改都从本质重写受影响的整段。它先于其他写作 Skill，那些 Skill 管文体和措辞。

`direct-prose` 面向需要鲜明立场与平实直白中英文表达的观点文、方法论长文、问题剖析、公开分享稿、演讲稿与决策备忘录：看对象开口、围绕核心矛盾破立分明敢下判断、严格保留原文证据与确信度、用实在动词与事实说话并砍掉中英文套话/官话/商业黑话/AI 新词/翻译腔，并严禁历史角色扮演或喊口号；剥离个人声音的受控技术英语（装有外部 `technical-language` 时交接，否则直接写平实去声音英文）、平稳克制的内部中文工程方案（装有外部 `technical-writing` 时交接，否则按克制语域直写）、对象定义与 README（先用 `crux-first-writing`）以及完整开发者文档（直接按任务导向成文）均不归本 Skill。

`scout` 负责在模糊、多轮问题中轻探路：先锚定 `Destination` 与 `Out of scope`，每轮只推进 1–2 个尖锐的 `Frontier` 探针、把未明朗分支停放为 `[fog]`，按需路由给原生 Skill，并在跨轮复杂探索中以扁平 `docs/notes/YYYY-MM-DD-<slug>.md` 原地翻态定案（不搬家、不依赖外部 Issue Tracker）。

`interview-me` 负责在关键需求缺失或用户显式请求时以单题附猜测访谈澄清真实意图，直至 ~95% 把握并以显式确认收口（由 `addyosmani/agent-skills@aeac41d` `interview-me`（MIT）演进而来，已移除未安装的外部下游 Skill 指针并对齐本仓原生协作与扁平笔记约定）。

`research` 负责基于一手资料开展外部调研与方案评估，围绕核心矛盾展开，用一手证据说明各方案在什么条件下成立、在实践中何处失效、取什么舍什么、所选路径的代价以及何种条件变化会推翻结论，等重记录正反两面证据并默认沉淀为带引用的仓库 Markdown 文档，背景巡礼与原始统计移至文末来源索引（由 `mattpocock/skills@59db609` `research`（MIT）演进而来）。

`inline-visual` 负责面向人解释多维关系、架构边界、时序/状态流转、阶段闸门或多方案取舍时主动提供轻量内联图：默认使用零工具开销的原生 Mermaid（L0），布局受限时退至 ≤150 行零 SVG 非卡片静态 HTML（L1，含围绕核心矛盾的统一机制对比）；跳过单点简答、命令回执与 Agent 间 HTML 视图（Agent 间传递结构规格允许直发高密度 Mermaid 源码或紧凑表格，日常短回执保持纯文本、不做装饰图）；独立整页报告或演示文稿（L2）若本机装有外部 `visual-explainer` 则交接，未安装时直接生成干净的静态 HTML 或结构化 Markdown。

`context-audit` 为**仅限显式手动或定时调用**的跨仓静态上下文审计 Skill（`disable-model-invocation: true` / `allow_implicit_invocation: false`）：围绕单一真源、机械归代码与零代理测试、查现实不信声明、默认只读与人工把关四条原则，分两步核查加三桶输出——① `git ls-files` + `realpath` 去重盘点（排除生成镜像/submodule/vendored/`LICENSE`，单独列报 gitignored 本地运行态与冻结归档，按常驻/按需混合/交付分层并报精确 UTF-8 字符与行数），同时检查被引用的非 `.md` 静态资产漂移、手工同步的多源并行清单，以及同路径冲突写层级或跨目录重名裸链歧义；② 只读双向校验约束与现实——删前 grep 保护运行时解析的 Markdown，读实际 CI/hook/linter/测试源码核查虚假弱检查与脚本存在性（不跑写缓存工具），把锁死 Markdown 字面措辞、焊死并行清单的 parity test 及数字替代行为的代理测试标为删减候选，并抽检生效配置与近期 `git log --stat`；③ 按三互斥桶（删冗余/已强制/漂移/并行副本与代理测试、转写时阻断或离线/延后检查、留极简判断并按需交已装外部 `writing-for-agents` 或就地收紧）输出人工把关清单。不调试业务脚本逻辑、不跨软链深扫外部兄弟仓库，与单篇写作润色、单会话复盘及 `evolve-agent-rules` 正交。

`evolve-agent-rules` 为 `agent-ops` 域 **显式手动调用** 的控制面变更治理安全闸门（`invocation: manual`，`disable-model-invocation: true` / `allow_implicit_invocation: false`，不计入 `auto` 描述上下文预算；零样式纯拓扑 Mermaid 骨架 + 双轨精简规则）：仅在用户显式调用以治理 `AGENTS.md`、`SKILL.md`、`core/soul.md`、Hook、注册表 `description_override` 或定时/后台 Agent 提示词的行为规则变更时启动（跳过纯错别字/断链修复、普通业务代码改动与有效行为不变的纯措辞润色）。按来源归属（谁率先发起，跨批准与委派保留）与最终 diff 有效影响面分流双轨（边界不清默认走完整流程，机械规则彻底下沉代码/CI 且无剩余行为散文时干净退出）：① **交互轻路径（L1–L4）**（人类当前会话率先发起且最终 diff 仅触及单个仓内/普通 `SKILL.md` 或单仓 `AGENTS.md`）：分诊（禁代理测试）→ 隔离分支起草与指令写作工艺（装有外部 `writing-for-agents` 时交接，否则就地按工艺原则打磨）→ 仅在用户要求或有实质取舍/层次疑虑时运行 1 轮快速跨供应商审查（未要求则跳过单改动盲检）→ 纯文本精简 Human Decision Gate 待人工拍板；② **完整 5 步硬流程（F1–F5）**（无人值守/Agent 率先提议，或即便人工发起但触及高影响面目标）：零错门禁与代码下沉分诊 → 隔离起草与指令写作工艺 → 强制去框定跨供应商红队审查 → 按最高风险分支分级验证（高影响面在显式授权后按按需参考 `references/blinded-check.md` 执行单改动盲检并如实记 verdict）→ 委托 `inline-visual` 呈现“先拆台后立论”的可视化 Human Decision Gate。双轨共守禁自降级、禁认知代理测试、绝不混入业务 PR、委托不内联且 AI 绝不自合并/自推送/自发布/自解锁。

`external-tools` 为 `engineering` 域 **显式手动调用**（`invocation: manual`，`disable-model-invocation: true` / `allow_implicit_invocation: false`，不计入 `auto` 描述上下文预算）的可扩展外部重型软件目录 Skill（首批收录 `storytold/craft-anything`）：承接“平时默认不安装、需要时由用户显式调用查阅”的分工（区别于自维护主包 `registry/skills.yaml` 与“要装但不自维护的外部插件/Skill”清单 `registry/external.yaml`），以后新增同类重型外部软件只往该目录追加条目，不每发现一个工具就多占一个主包 Skill 名额；明示取舍：放弃遇逆向场景时的自动发现，换取不计入 `auto` 描述预算、仅通过显式手动调用触发（若恢复为 `auto`，须确保满足 `auto_budget` 硬帽）；坚持只读先查本机可用性、经用户明确同意后再装或临时运行、绝不静默安装、绝不把重型工具 MCP 挂成全局常驻，并明示洁净室授权/法律红线与 early alpha 边界。

`codegraph` 为 `engineering` 域 **显式手动调用**（`invocation: manual`，`disable-model-invocation: true` / `allow_implicit_invocation: false`，不计入 `auto` 描述上下文预算）的本地 CodeGraph CLI/MCP 适配 Skill：仅在用户显式调用做跨文件调用链、影响半径、受影响测试或经同意的 CodeGraph 配置时加载；工具或索引不可用时无阻塞降级为常规代码搜索，绝不静默安装、建索引或改全局 MCP。

`subagent-delegation` 为 `agent-ops` 域跨端通用的自动触发轻 Skill（`invocation: auto`，不含任何 Codex 或特定客户端私有工具参数）：仅在权衡重型/跨目录子代理委派、并行探索/核验或给子代理选档时加载，对极简任务、短问题、简单追问、已知小文件、单一事实与奠基文档直接自主完成、跳过加载且不派子代理（写操作服从既有角色与授权规则）。按实际阅读/检索工作量而非提问字数划分直办与并发派发；确立跨 Agent 三态模型选档（只读检索/探索：宿主固定轻量默认沿用默认；默认继承重主模型且支持选档时显式降档如 Antigravity 选 `flash`/`flash_lite`；无选档或禁嵌套时不编造参数，走宿主默认或就地完成）；强调自包含委派与顺出处抽查（奠基文档由主线程通读，待改代码由实际执行编辑的一方通读，绝不重读外包全文）；并划清角色与授权双红线（若角色禁直写且用户禁派人或未授权写入，既不越权直改也不擅自派写入 Worker，停下说明缺口交用户决定）。

`engineering-principles` 为 `engineering` 域基础软件工程方法论自动触发 Skill（`invocation: auto`，完全自包含、跨平台跨语言通用）：分两组收拢 11 条与 `core/soul.md` 及外部白名单（`tdd`、`prototype`）零重叠的工程硬工艺启发（组 1 数据/类型/边界/体验：数据结构先行、领域建模、系统边界校验、静态类型约束、降低读者负载、体验优先；组 2 演进/可靠/杠杆：先造可重跑工具、幂等收敛——本地文件用临时文件+原子重命名、DB/API/云端用幂等键/upsert/状态收敛、可验证小单元排序、无在途跨版本/滚动发布/回滚兼容/外部契约时同波次迁移删旧、明确阶段边界下目标态收敛）；按需仅激活 1–3 条并按任务相称验证（未跑层级直标 `unverified`），严守角色/写授权与人工闸门，跳过非编程任务与简单机械小改。

`skill-composer` 为 `agent-ops` 域 **显式手动调用**（`invocation: manual`，`disable-model-invocation: true` / `allow_implicit_invocation: false`，不计入 `auto` 描述上下文预算）的轻量动态元编排 Skill：维护主包 15 个自维护 Skill 的正交套件地图（`auto` 10 项按 `domain` + `manual` 5 项）以及对 `registry/external.yaml` 外部 Skill 的可选软交接（未装则按核心原则就地完成），仅在用户显式调用以编排跨 ≥2 个职责域任务或询问如何组合套件时启动（映射真实缺口 → 逐段执行并显式交接/遵守人工闸门 → 仅剩单技能时立即退出），绝不内联原子 Skill 正文或物化为重型编排引擎，与 `scout`（纯多轮探路）、单技能和简单任务划清边界。

外部第三方插件与指定上游 Skill 不再放进 `upstream/` 打包，统一声明在 [`registry/external.yaml`](../registry/external.yaml)；`.agents/skills/` 和 `plugins/oydodo-skills/skills/` 为构建生成产物（源头与生成目录规矩见 [AGENTS.md](../AGENTS.md)）。

## 常驻 Soul 与两个判断核心各管各的

- **常驻 Soul**（[`core/soul.md`](../core/soul.md)）：融汇《矛盾论》《实践论》、《道德经》与霍兰德《涌现》的认识和行动底色（含语义与机制边界）。它不是按需 Skill，也不强制其他 Skill 走固定流程。
- `independent-judgment`：凭证据判断，双向审视用户与自身上一轮的前提和出发点，按内在矛盾与变化节奏划清边界，必要时建设性地指出问题；不为反对而反对，尊重用户知情后的选择。
- `crux-first-reasoning`：先核验用户与自身出发点、锚定目标与差距，把沿袭的惯例、类比和表面噪音剥回物理、逻辑或组织底层的真实约束（第一性原理、由表及里），按内在矛盾与变化节奏区分对象层次，再在当前阶段定位起主导作用的矛盾与翻转条件（不盲目推倒重写），然后才验证可能改变判断的不确定处，并讲清为什么其他因素是次要的。

两个判断 Skill 独立触发、按需联动，不强制简单任务走固定流程；出现真实缺口时自然呼应 `interview-me`、`scout`、`research` 等同套件 Skill。情景：如果把“核心”当成每次都要走的流程，简单查询也会被拖进完整分析。

`crux-first-reasoning` 以前是先找“影响大、证据弱的假设”，2026-10-30 改为先找主要矛盾，理由见 [CHANGELOG](../CHANGELOG.md) 0.1.6。

## 怎样算改好了

正例看复杂任务是否抓住主要矛盾、讲清主次和依据；反例看简单任务能否直接完成。不能只凭 Agent 自述、构建成功或 ZIP 存在，就说行为有效。各 Skill 的测试案例在它自己的 `references/evaluation.md` 及 [`tests/core-routing.md`](../tests/core-routing.md)。

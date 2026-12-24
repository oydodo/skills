# 精选与剪枝

**当前主包精选 15 个自维护独立 Skill（`invocation: auto` 11 项 + `invocation: manual` 4 项）+ 1 份常驻 Soul**（另以 [`registry/external.yaml`](external.yaml) 声明要装但不自维护的外部原生插件与指定上游 Skill，不打入主包；默认不装、显式手动查阅的重型外部软件则统一收纳于手动目录 Skill `skills/external-tools/`）：原 `philosophical-foundation` 已退役为常驻 Soul（[`core/soul.md`](../core/soul.md)），主包以 [`registry/skills.yaml`](skills.yaml) 为唯一正交分类真源（`invocation` 触发轴 × `domain` 互斥职责域轴 + `auto_budget` 物理硬预算帽 `<= 12` 项 / `<= 4,000` 字符）；对已外移的第三方 Skill 保持软交接（本机已安装时交接，未安装时按核心原则就地完成）。

| 状态 | 数量 | 说明 |
| --- | ---: | --- |
| 常驻 Soul | 1 | `core/soul.md`（非按需 Skill；三源融合：毛泽东《矛盾论》《实践论》、老子《道德经》、霍兰德《涌现》） |
| 主包精选 Skill（纯自维护） | 15（11/12 auto + 4 manual） | **`auto`（11 · 3,696/4,000c）**：`cognition` 3（`independent-judgment`、`crux-first-reasoning`、`interview-me`）、`investigation` 2（`scout`、`research`）、`engineering` 1（`engineering-principles`）、`writing` 2（`crux-first-writing`、`direct-prose`）、`presentation` 1（`inline-visual`）、`agent-ops` 2（`subagent-delegation`、`evolve-agent-rules`）；**`manual`（4 · 0 常驻税）**：`engineering` 2（`codegraph`、`external-tools`）、`agent-ops` 2（`context-audit`、`skill-composer`） |
| 外部声明清单（`registry/external.yaml`） | 5 项来源（11 个 Skill，均为 `active`） | 不打入主包，经用户确认后原生安装：核心外部 3 项（`DietrichGebert/ponytail` 全量原生插件、`nicobailon/visual-explainer` 原生插件/Skill、`mattpocock/skills` 严格 7 项，含 `tdd` 试装）+ 写作外部 2 项（`technical-writing`、`technical-language`） |
| Matt 未选中 | 23 | 如 wayfinder、code-review、implement-spec；避免无需求地引入完整工程编排或前置式盘问（外部清单严禁整仓全装） |
| DSH 项目专用 | 19 | 已移除 Git submodule，仅以普通参考链接保留在 `registry/external.yaml` `references` 段与 `registry/other-sources.md`，不进入主包 |
| 其他未选中 | 10 | 按真实任务与效果再考虑 |
| 自维护暂停 | 2 | codex-appserver-doctor、remote-html-preview |
| Codas 排除 | 12 | 含 10 个 `codas-*`、`code-explainer` 及历史项目内 `codas/codegraph`（区别于开源 `codegraph` 适配），不与通用精选混合 |

## 本轮取舍与保留边界

- **单源正交分类重构与三项确定性硬预算门禁（`registry/skills.yaml` v30 → v31，自维护 auto `14 → 11`、显式手动 `1 → 4`，常驻 `description` `4,844 → 3,696` 字符 / `-1,148c` / `-23.7%`）**：① 彻底移除互相打架的 `category` + `capability_layer` 双重分类字段，收敛为 `registry/skills.yaml` 单一正交真源——`invocation: auto | manual` × 单一互斥 `domain`（`cognition` / `investigation` / `engineering` / `writing` / `presentation` / `agent-ops`）+ 顶层物理上下文硬预算帽 `auto_budget`（`max_auto_skills: 12`、`max_auto_description_chars: 4000`，当前 `11/12`、`3,696/4,000c`）；② 将 `skill-composer`、`codegraph`、`external-tools` 与已有 `context-audit` 一并收口为 `invocation: manual`（`0c` 常驻税），明确记录 `external-tools` 转手动的取舍（放弃遇逆向场景自动发现，换取全局零常驻税，随时可回滚）；③ 在 `scripts/build_plugins.py` 与单测下沉 3 项确定性机械硬校验（物理 `auto_budget` 超帽即 FAIL、删除单测硬编码集合并由 `registry/skills.yaml` 单源强校验全部 15 项显隐式配置与双镜像一致、扩展 `registry/external.yaml` 名称/别名/上游 basename/未声明重叠冲突校验；严守零散文行数/字数代理测试红线）；④ 清理双套分层图，`README.md` 与 `plugins/oydodo-skills/README.md` 只画本仓单源正交模型（不再混画外部原生包），并在 `docs/skill-lifecycle.md` 固化“主体只写场景/边界/可执行动作，长理论沉入 `references/`”规范。

- **新增第二层基础软件工程方法论自动触发 Skill `engineering-principles`（主包 14 → 15，归入 `development` / `coding`）**：按三层架构分工，L1（`core/soul.md` + 现有通用认知/写作/编排/治理 Skill + `registry/external.yaml` 可选外部白名单）保持零改动，L3（可选重型外部命令包）默认保持显式手动触发（零常驻税），L2 由完全自包含、随主包跨平台分发的 `engineering-principles` 承接 **11 条**真正零重叠的软件工程硬工艺启发（组 1 数据/类型/边界/体验 6 条 + 组 2 演进/可靠/杠杆 5 条）；刻意不收录行为测试（恪守下方“不自维护同类 `behavior-first-testing`”口径，继续交由外部白名单 `tdd`）与多原型探路（避免与外部 `prototype` 争抢自动路由）；按需仅激活 1–3 条并附生产级防教条/防越权护栏（有在途跨版本消费者/滚动发布窗口/回滚兼容/外部契约时保留过渡窗口、非文件 DB/API/云端幂等用幂等键/upsert/状态收敛而不强求本地文件 rename、按任务相称验证或直标 `unverified`），跳过非编程任务与简单机械小改。

- **将上游 Matt `tdd` 纳入 [`registry/external.yaml`](external.yaml) 原生试装（`mattpocock-selected` 6 → 7，主包仍为 14 项零改动）**：不自维护同类 `behavior-first-testing` Skill，避免重复造轮子与新增常驻上下文；先通过 `registry/external.yaml` 的声明式白名单原生试装 `mattpocock/skills` 的 `skills/engineering/tdd`（须经用户明确确认后才在本机安装），继续严禁整仓全装并继续排除 `wayfinder`、`code-review` 等未选项；试装期重点观测上游当前已知摩擦 `#607`（前置询问 seam/mock 边界）与 `#746`（缺少针对琐碎/非 TDD 任务的显式跳过门禁）。

- **新增跨端自动触发子代理委派与提速 Skill `subagent-delegation`（主包 13 → 14，归入 `agent-engineering` / `agent-quality`）**：源于 `2026-12-15` Antigravity 慢响应排查（定位“短追问套娃派高思考档子代理”为次因）及 Vault Item #57 拍板，将 `~/.codex/multi-agent.md` L1–L34 跨 Agent 通用框架抽离为全端共用轻 Skill（不写进 `AGENTS.md`，不塞进常驻 `core/soul.md`，彻底剥离 L36–L50 Codex 私有机制）。① 门禁式短 `description` 仅在权衡重型/跨目录委派、并行探索或选档时加载，极简任务/短追问/已知小文件/奠基文档直接自主完成、跳过加载且不派子代理（写操作服从既有角色与授权规则）；② 正文精简为 4 节——按实际工作量而非提问字数决定直办或并发派发、三态模型选档（固定轻默认 / 显式降档防 `inherit` / 无选档或禁嵌套退路）、自包含委派与压缩抽查（奠基文档主线程通读，待改代码由实际编辑方通读）、以及角色与授权双红线（无授权且禁直写时停下说明缺口交用户决定）。

- **新增按需外部软件目录 Skill `external-tools`（主包 12 → 13，首批收录 `storytold/craft-anything`），确立三层分工边界**：① `registry/skills.yaml` 仅放要装且自维护的主包；② `registry/external.yaml` 仅放要装但不自维护的外部插件/Skill（严禁塞入默认不装的重型软件如 `craft-anything`）；③ `skills/external-tools/` 承载“平时默认不装，但让 Agent 遇到对应重型场景时能意识到该工具并安全提醒/调用”的单一可扩展目录，以后再发现同类重型外部软件只往该目录增补条目，不再每发现一个工具就多占一个主包 Skill 名额，并硬性约束绝不静默安装、绝不把重型工具 MCP（如 `craft-anything-cli mcp` 约 320 个工具）挂进全局常驻配置。

- **拆分自维护主包（12 项 + `core/soul.md`）与外部声明清单（[`registry/external.yaml`](external.yaml)），实现全仓零 Submodule**：从 `registry/skills.yaml` 移除全部 11 项第三方 Skill（`ponytail`、`grilling`、`domain-modeling`、`prototype`、`diagnosing-bugs`、`writing-for-agents`、`retro`、`visual-explainer`、`technical-writing`、`technical-documentation`、`technical-english`），干净移除全部 7 个 Git submodule（6 个第三方精选上游 + `upstream/deepseek-harness`）、`.gitmodules`、`scripts/checkout-dsh-skills.sh` 与空监控 `.github/dependabot.yml`；`deepseek-harness` 改为普通参考链接保留在 `registry/external.yaml` `references` 段与 `registry/other-sources.md`。原因：`ponytail` 与 `visual-explainer` 在上游提供完整的原生插件/钩子/扩展/渲染器，用 submodule 只静态转包 `SKILL.md` 会削弱原生能力并增加重复维护成本；`mattpocock/skills` 指定 6 项与 3 个写作上游同样无需在本仓静态转包。外移后在 `registry/external.yaml` 全部以正式 `active` 条目明确来源、安装形态、按端命令、校验命令与人工确认闸门（`ponytail` 保持上游默认常驻行为、不配置 `defaultMode: off`；`mattpocock/skills` 严格仅装 6 项、严禁整仓全装），并将 12 项自维护 Skill 对外部 Skill 的引用全部降级为“本机已装则交接、未装则按核心原则就地完成”。

- 新增中层控制面治理硬流程 **`evolve-agent-rules`**（21 → 22，归入 `agent-quality` 能力层，条件自动触发，以零样式纯拓扑 Mermaid 骨架明确机械域 vs 认知域边界）与顶层轻量动态元编排 **`skill-composer`**（22 → 23，归入 `composition` 能力层，条件自动触发），同步增强 **`context-audit`** Mode 2（新增全 Mode 2 强制 Negative Control 与去考试化提示词规范，并新增面向单改动验证的轻量 **Mode 2b** 盲检），并微调上游 **`writing-for-agents`** 的 `description_override`（正文零改动）：明确区分单篇指令写作工艺（`writing-for-agents`）与端到端控制面行为变更治理（`evolve-agent-rules`），以及纯多轮探路（`scout`）/单技能任务与真正跨 2+ 能力层的动态组合（`skill-composer`）。全套坚持“绝不内联原子 Skill 正文、绝不物化为重型编排引擎、不为认知目标造行数/子串代理测试、AI 绝不自合并控制面变更”的硬边界。
- 新增自维护跨语种直白写作 Skill **`direct-prose`**（20 → 21，归入 `writing` 能力层，模型可主动触发），并将上游受控技术英语 Skill 从原名重命名为 **`technical-english`**（继续固定 `upstream/technical-language-skill` 正文不改，仅在 `registry/skills.yaml` 声明 `source_name` 与收紧 `description_override`），同步收紧 `technical-writing` 触发边界：`direct-prose` 承接需要鲜明立场与平实直白论证的中英文观点文、方法论长文、问题剖析、公开分享稿、演讲稿与决策备忘录，严格保留原文证据与确信度并严禁历史角色扮演或喊口号；`technical-english` 聚焦刻意剥离个人声音的 ASD-STE100 受控技术英语（含待翻译英文源稿）；`technical-writing` 聚焦平稳、克制的内部中文工程设计文档、RFC、评审稿与架构说明。同步扩展 `crux-first-reasoning` 触发与第 2 步以覆盖“第一性原理 / 由表及里”拆解，并将其锚定在当前阶段主次约束与翻转条件上，防止沦为盲目推倒重写。
- 新增自维护可视化 Skill **`inline-visual`**（19 → 20，归入 `presentation` 能力层，模型可主动触发）：面向人解释多维关系、架构/边界、时序交互、状态流转、阶段路线/闸门或多方案取舍时，优先用零工具开销的原生 Mermaid（L0），在 Mermaid 布局受限时退至 ≤150 行零 SVG 非卡片静态 HTML（L1，含围绕核心矛盾的统一机制对比）；跳过单点简答、命令回执与 Agent 间渲染式 HTML 视图（`v0.1.43` 修订：结构规格可直传高密度 Mermaid 源码，代码围栏中的 HTML 源码/补丁/数据不受此限，日常短消息不做装饰图），独立整页报告或演示文稿转交 `visual-explainer`（L2）。
- 新增自维护显式调用 Skill **`context-audit`**（18 → 19，归入 `agent-quality` 能力层，设 `disable-model-invocation: true` 与 `allow_implicit_invocation: false`）：面向跨仓 Agent 可读散文审计、机械规则转代码检查（linter/类型/CI/单测）与预注册盲评 A/B/C 消融验证；定时/无人值守运行强制只读、删改必须经人工把关，并在消融中保护低频或超纲专项 Skill 不被误删，与 `writing-for-agents`（单篇写作工艺）和 `retro`（单会话日志复盘）正交。
- 新增自维护轻探路 Skill **`scout`**（17 → 18）：将多轮模糊问题探路与 Coordinator 调度解耦，1 页零 Tracker 设计；先锚定 `Destination` + `Out of scope`，每轮仅推 1–2 个 `Frontier` 探针并停放 `[fog]`，按需路由原生 Skill，复杂跨轮探索以扁平 `docs/notes/YYYY-MM-DD-<slug>.md` 原地翻态定案（不搬家、不污染父级 README）。
- `interview-me` 升格为自维护 Skill（第三方 12 → 11，自维护 6 → 7，移除不再使用的 `upstream/addyosmani-agent-skills` submodule）：保留原 `addyosmani/agent-skills@aeac41d`（MIT）的全部核心访谈工艺，移除 5 个本仓未安装的外部下游 Skill 死指针，改接原生协作栈（`scout`、`research`、`prototype`、`grilling`）与扁平 `docs/notes/YYYY-MM-DD-<slug>.md` 约定。
- `wayfinder` 退役（v0.1.22，取消单成员 `navigation` 层）：前置式长链决策盘问与实践先行、边探边修正的节奏冲突，在真实项目中未能跑通；退回未选清单（见 [本机盘点快照](installed-snapshot.md)），保留 `grilling`、`domain-modeling`、`prototype` 及三项工程质量 Skill。
- `research` 升格为自维护 Skill（第三方 14 → 12，自维护 4 → 5）：原 Matt 上游版本仅 12 行且只要求派后台 Agent 查一手资料；改由 [`skills/research/SKILL.md`](../skills/research/SKILL.md) 独立维护，纳入正反两面证据等重记录（含否决理由、红线与盲区）、本质优先分层、默认持久化与无 Issue Tracker 依赖，使编排层只管调度、调研方法归属 `research` 本身。
- `philosophical-foundation` 退役（19 → 18）：认识论与行动底色属于开局常驻，不适合作为按需触发 Skill；迁入单源 `core/soul.md` + `docs/soul/`，保留全部语义边界与反例评测资产。
- `writing-for-agents`：专供 Agent 可读文档和 Skill 的指令质量治理；避免与普通技术写作重复。
- `diagnosing-bugs`：复杂、间歇性故障或性能回归的复现—定位—验证闭环；简单 Bug 不强制启动完整流程。
- `retro`：基于会话证据优化指令、工具和检查。**只由用户主动调用**；上游依赖的 `writing-for-agents` 已一并精选。
- `code-review`、`codebase-design` 等继续保留为候选；其中的方法论可借鉴，但不因此自动绑定完整 Matt 工程流程。

**停用原则**：先通过正例与负例检验主包十五个自维护 Skill 与常驻 Soul（以及按需安装的外部 Skill）的路由和实际行为，再做可逆剪枝。精选与 Plugin 分发并未改变旧版本机 80 项安装快照；不得声称客户端当前仅加载这十五项。

[主包精选清单](skills.yaml) · [外部原生安装清单](external.yaml) · [本机盘点快照](installed-snapshot.md) · [其他来源核实](other-sources.md) · [路由测试](../tests/core-routing.md) · [统一更新 SOP](../docs/skill-lifecycle.md)

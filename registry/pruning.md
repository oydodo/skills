# 精选与剪枝

**当前精选 23 个独立 Skill + 1 份常驻 Soul**：原 `philosophical-foundation` 已退役为常驻 Soul（[`core/soul.md`](../core/soul.md)），按需判断核心保留 `independent-judgment` 与 `crux-first-reasoning` 两项；套件采用三层积木组合结构（21 个原子积木 + 1 个中层控制面硬流程 `evolve-agent-rules` + 1 个顶层动态元编排 `skill-composer`），所有能力仍按实际任务独立触发。原版第三方 Skill 通过固定 commit 的 Submodule 分发，不直接修改指令正文；构建保留用户主动触发标志。

| 状态 | 数量 | 说明 |
| --- | ---: | --- |
| 常驻 Soul | 1 | `core/soul.md`（非按需 Skill；三源融合：毛泽东《矛盾论》《实践论》、老子《道德经》、霍兰德《涌现》） |
| 精选 Skill | 23 | 编排 1 / 判断 1 / 认知 4 / 探路调研原型 3 / 编码与故障 3 / Agent 质量与治理 4 / 可视化 2 / 技术表达 5 |
| 第三方精选 | 11 | 来自 6 个受控 Git Submodule，其中 Matt 的 6 项 Skill 来自同一个 Submodule |
| 自维护精选 | 12 | 两个判断核心 + `interview-me` + `scout` + `research` + `crux-first-writing` + `direct-prose` + `inline-visual` + `codegraph` 工具适配 + `context-audit` + `evolve-agent-rules` + `skill-composer` |
| Matt 未选中 | 24 | 如 wayfinder、code-review、tdd、implement-spec；避免无需求地引入完整工程编排或前置式盘问 |
| DSH 项目专用 | 19 | 不进入通用精选 |
| 其他未选中 | 10 | 按真实任务与效果再考虑 |
| 自维护暂停 | 2 | codex-appserver-doctor、remote-html-preview |
| Codas 排除 | 12 | 含 10 个 `codas-*`、`code-explainer` 及历史项目内 `codas/codegraph`（区别于开源 `codegraph` 适配），不与通用精选混合 |

## 本轮取舍与保留边界

- 新增中层控制面治理硬流程 **`evolve-agent-rules`**（21 → 22，归入 `agent-quality` 能力层，条件自动触发，以零样式纯拓扑 Mermaid 骨架明确机械域 vs 认知域边界）与顶层轻量动态元编排 **`skill-composer`**（22 → 23，归入 `composition` 能力层，条件自动触发），同步增强 **`context-audit`** Mode 2（新增全 Mode 2 强制 Negative Control 与去考试化提示词规范，并新增面向单改动验证的轻量 **Mode 2b** 盲检），并微调上游 **`writing-for-agents`** 的 `description_override`（正文零改动）：明确区分单篇指令写作工艺（`writing-for-agents`）与端到端控制面行为变更治理（`evolve-agent-rules`），以及纯多轮探路（`scout`）/单技能任务与真正跨 2+ 能力层的动态组合（`skill-composer`）。全套坚持“绝不内联原子 Skill 正文、绝不物化为重型编排引擎、不为认知目标造行数/子串代理测试、AI 绝不自合并控制面变更”的硬边界。
- 新增自维护跨语种直白写作 Skill **`direct-prose`**（20 → 21，归入 `writing` 能力层，模型可主动触发），并将上游受控技术英语 Skill 从原名重命名为 **`technical-english`**（继续固定 `upstream/technical-language-skill` 正文不改，仅在 `registry/skills.yaml` 声明 `source_name` 与收紧 `description_override`），同步收紧 `technical-writing` 触发边界：`direct-prose` 承接需要鲜明立场与平实直白论证的中英文观点文、方法论长文、问题剖析、公开分享稿、演讲稿与决策备忘录，严格保留原文证据与确信度并严禁历史角色扮演或喊口号；`technical-english` 聚焦刻意剥离个人声音的 ASD-STE100 受控技术英语（含待翻译英文源稿）；`technical-writing` 聚焦平稳、克制的内部中文工程设计文档、RFC、评审稿与架构说明。同步扩展 `crux-first-reasoning` 触发与第 2 步以覆盖“第一性原理 / 由表及里”拆解，并将其锚定在当前阶段主次约束与翻转条件上，防止沦为盲目推倒重写。
- 新增自维护可视化 Skill **`inline-visual`**（19 → 20，归入 `presentation` 能力层，模型可主动触发）：面向人解释多维关系、架构/边界、时序交互、状态流转、阶段路线/闸门或多方案取舍时，优先用零工具开销的原生 Mermaid（L0），在 Mermaid 布局受限时退至 ≤150 行零 SVG 非卡片静态 HTML（L1，含围绕核心矛盾的统一机制对比）；严格跳过单点简答、命令回执与所有 Agent 间通信，独立整页报告或演示文稿转交 `visual-explainer`（L2）。
- 新增自维护显式调用 Skill **`context-audit`**（18 → 19，归入 `agent-quality` 能力层，设 `disable-model-invocation: true` 与 `allow_implicit_invocation: false`）：面向跨仓 Agent 可读散文审计、机械规则转代码检查（linter/类型/CI/单测）与预注册盲评 A/B/C 消融验证；定时/无人值守运行强制只读、删改必须经人工把关，并在消融中保护低频或超纲专项 Skill 不被误删，与 `writing-for-agents`（单篇写作工艺）和 `retro`（单会话日志复盘）正交。
- 新增自维护轻探路 Skill **`scout`**（17 → 18）：将多轮模糊问题探路与 Coordinator 调度解耦，1 页零 Tracker 设计；先锚定 `Destination` + `Out of scope`，每轮仅推 1–2 个 `Frontier` 探针并停放 `[fog]`，按需路由原生 Skill，复杂跨轮探索以扁平 `docs/notes/YYYY-MM-DD-<slug>.md` 原地翻态定案（不搬家、不污染父级 README）。
- `interview-me` 升格为自维护 Skill（第三方 12 → 11，自维护 6 → 7，移除不再使用的 `upstream/addyosmani-agent-skills` submodule）：保留原 `addyosmani/agent-skills@aeac41d`（MIT）的全部核心访谈工艺，移除 5 个本仓未安装的外部下游 Skill 死指针，改接原生协作栈（`scout`、`research`、`prototype`、`grilling`）与扁平 `docs/notes/YYYY-MM-DD-<slug>.md` 约定。
- `wayfinder` 退役（v0.1.22，取消单成员 `navigation` 层）：前置式长链决策盘问与实践先行、边探边修正的节奏冲突，在真实项目中未能跑通；退回未选清单（见 [本机盘点快照](installed-snapshot.md)），保留 `grilling`、`domain-modeling`、`prototype` 及三项工程质量 Skill。
- `research` 升格为自维护 Skill（第三方 14 → 12，自维护 4 → 5）：原 Matt 上游版本仅 12 行且只要求派后台 Agent 查一手资料；改由 [`skills/research/SKILL.md`](../skills/research/SKILL.md) 独立维护，纳入正反两面证据等重记录（含否决理由、红线与盲区）、本质优先分层、默认持久化与无 Issue Tracker 依赖，使编排层只管调度、调研方法归属 `research` 本身。
- `philosophical-foundation` 退役（19 → 18）：认识论与行动底色属于开局常驻，不适合作为按需触发 Skill；迁入单源 `core/soul.md` + `docs/soul/`，保留全部语义边界与反例评测资产。
- `writing-for-agents`：专供 Agent 可读文档和 Skill 的指令质量治理；避免与普通技术写作重复。
- `diagnosing-bugs`：复杂、间歇性故障或性能回归的复现—定位—验证闭环；简单 Bug 不强制启动完整流程。
- `retro`：基于会话证据优化指令、工具和检查。**只由用户主动调用**；上游依赖的 `writing-for-agents` 已一并精选。
- `code-review`、`tdd`、`codebase-design` 等继续保留为候选；其中的方法论可借鉴，但不因此自动绑定完整 Matt 工程流程。

**停用原则**：先通过正例与负例检验二十三个 Skill 与常驻 Soul 的路由和实际行为，再做可逆剪枝。精选与 Plugin 分发并未改变旧版本机 80 项安装快照；不得声称客户端当前仅加载这二十三项。

[精选清单](skills.yaml) · [本机盘点快照](installed-snapshot.md) · [其他来源核实](other-sources.md) · [路由测试](../tests/core-routing.md) · [统一更新 SOP](../docs/skill-lifecycle.md)

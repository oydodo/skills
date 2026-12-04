# 自维护 Skill

本目录是本仓库自己维护的 8 个 Skill 的源码：两个判断核心 `independent-judgment`、`crux-first-reasoning`，需求访谈 Skill `interview-me`，轻探路 Skill `scout`，调研 Skill `research`，写作 Skill `crux-first-writing`，CodeGraph 工具适配 `codegraph`，以及显式调用的跨仓上下文审计与消融 Skill `context-audit`。

原 `philosophical-foundation` 已从按需 Skill 退役，升格为单源常驻 Soul（[`core/soul.md`](../core/soul.md)，深度思想源流见 [`docs/soul/README.md`](../docs/soul/README.md)）。

`crux-first-writing` 是 `crux-first-reasoning` 在写作上的对应：后者围绕主要矛盾组织判断，前者围绕对象的本质组织讲“它是什么”的文字，每次修改都从本质重写受影响的整段。它先于其他写作 Skill，那些 Skill 管文体和措辞。

`scout` 负责在模糊、多轮问题中轻探路：先锚定 `Destination` 与 `Out of scope`，每轮只推进 1–2 个尖锐的 `Frontier` 探针、把未明朗分支停放为 `[fog]`，按需路由给原生 Skill，并在跨轮复杂探索中以扁平 `docs/notes/YYYY-MM-DD-<slug>.md` 原地翻态定案（不搬家、不依赖外部 Issue Tracker）。

`interview-me` 负责在关键需求缺失或用户显式请求时以单题附猜测访谈澄清真实意图，直至 ~95% 把握并以显式确认收口（由 `addyosmani/agent-skills@aeac41d` `interview-me`（MIT）演进而来，已移除未安装的外部下游 Skill 指针并对齐本仓原生协作与扁平笔记约定）。

`research` 负责基于一手资料开展外部调研与方案评估，等重记录正反两面证据（含否决理由、红线与盲区）并默认沉淀为带引用的仓库 Markdown 文档，不依赖外部 Issue Tracker（由 `mattpocock/skills@59db609` `research`（MIT）演进而来）。

`context-audit` 为**仅限显式手动或定时调用**的跨仓 Agent 散文审计 Skill（`disable-model-invocation: true` / `allow_implicit_invocation: false`）：模式 1（默认）盘点仓库内全部 Agent 可读散文并三分类（删重复、转机械检查、留极简判断），定时/无人值守运行严格只读、删改需人工授权；模式 2 提供预注册剪枝阈值、3 次隔离复现、工具轨迹防泄漏审查与独立模型盲评的 A/B/C 消融协议（并显式保护低频/超纲专项 Skill 不被误删），无隔离多跑能力时诚实标明未执行。与 `writing-for-agents`（单篇写作工艺）和 `retro`（单会话日志复盘）正交。

不在这里的：第三方 Skill 在 `upstream/` 以固定提交引入；`.agents/skills/` 和 `plugins/oydodo-skills/skills/` 里是构建生成的副本，不在那里改。

## 常驻 Soul 与两个判断核心各管各的

- **常驻 Soul**（[`core/soul.md`](../core/soul.md)）：融汇《矛盾论》《实践论》、《道德经》与霍兰德《涌现》的认识和行动底色（含语义与机制边界）。它不是按需 Skill，也不强制其他 Skill 走固定流程。
- `independent-judgment`：凭证据判断，必要时建设性地指出问题；不为反对而反对，尊重用户知情后的选择。
- `crux-first-reasoning`：先看目标和现状差在哪，再找起主导作用的矛盾，然后才验证可能改变判断的不确定处，并讲清为什么其他因素是次要的。

两个判断 Skill 各自独立，按任务单独触发，不是必须依次走完的流程；简单任务直接完成。情景：如果把“核心”当成每次都要走的流程，简单查询也会被拖进完整分析。

`crux-first-reasoning` 以前是先找“影响大、证据弱的假设”，2026-10-30 改为先找主要矛盾，理由见 [CHANGELOG](../CHANGELOG.md) 0.1.6。

## 怎样算改好了

正例看复杂任务是否抓住主要矛盾、讲清主次和依据；反例看简单任务能否直接完成。不能只凭 Agent 自述、构建成功或 ZIP 存在，就说行为有效。各 Skill 的测试案例在它自己的 `references/evaluation.md` 及 [`tests/core-routing.md`](../tests/core-routing.md)。

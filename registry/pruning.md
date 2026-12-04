# 精选与剪枝

**当前精选 17 个独立 Skill + 1 份常驻 Soul**：原 `philosophical-foundation` 已退役为常驻 Soul（[`core/soul.md`](../core/soul.md)），按需判断核心保留 `independent-judgment` 与 `crux-first-reasoning` 两项；其余能力按实际任务触发。原版第三方 Skill 通过固定 commit 的 Submodule 分发，不直接修改指令正文；构建保留用户主动触发标志。

| 状态 | 数量 | 说明 |
| --- | ---: | --- |
| 常驻 Soul | 1 | `core/soul.md`（非按需 Skill；三源融合：毛泽东《矛盾论》《实践论》、老子《道德经》、霍兰德《涌现》） |
| 精选 Skill | 17 | 判断 1 / 认知 4 / 调研原型 2 / 编码与故障 3 / Agent 质量 2 / 可视化 1 / 技术表达 4 |
| 第三方精选 | 12 | 其中 Matt 的 6 项 Skill 来自同一个受控的 Git Submodule |
| 自维护精选 | 5 | 两个判断核心 + `crux-first-writing` + `research` + `codegraph` 工具适配 |
| Matt 未选中 | 24 | 如 wayfinder、code-review、tdd、implement-spec；避免无需求地引入完整工程编排或前置式盘问 |
| DSH 项目专用 | 19 | 不进入通用精选 |
| 其他未选中 | 10 | 按真实任务与效果再考虑 |
| 自维护暂停 | 2 | codex-appserver-doctor、remote-html-preview |
| Codas 排除 | 12 | 不与 Codas 项目内独立工作流混合 |

## 本轮取舍与保留边界

- `wayfinder` 退役（18 → 17，取消单成员 `navigation` 层）：前置式长链决策盘问与实践先行、边探边修正的节奏冲突，在真实项目中未能跑通；退回 `not_selected.matt`，保留 `grilling`、`domain-modeling`、`prototype` 及三项工程质量 Skill。
- `research` 升格为自维护 Skill（第三方 14 → 12，自维护 4 → 5）：原 Matt 上游版本仅 12 行且只要求派后台 Agent 查一手资料；改由 [`skills/research/SKILL.md`](../skills/research/SKILL.md) 独立维护，纳入正反两面证据等重记录（含否决理由、红线与盲区）、本质优先分层、默认持久化与无 Issue Tracker 依赖，使编排层只管调度、调研方法归属 `research` 本身。
- `philosophical-foundation` 退役（19 → 18）：认识论与行动底色属于开局常驻，不适合作为按需触发 Skill；迁入单源 `core/soul.md` + `docs/soul/`，保留全部语义边界与反例评测资产。
- `writing-for-agents`：专供 Agent 可读文档和 Skill 的指令质量治理；避免与普通技术写作重复。
- `diagnosing-bugs`：复杂、间歇性故障或性能回归的复现—定位—验证闭环；简单 Bug 不强制启动完整流程。
- `retro`：基于会话证据优化指令、工具和检查。**只由用户主动调用**；上游依赖的 `writing-for-agents` 已一并精选。
- `code-review`、`tdd`、`codebase-design` 等继续保留为候选；其中的方法论可借鉴，但不因此自动绑定完整 Matt 工程流程。

**停用原则**：先通过正例与负例检验十七个 Skill 与常驻 Soul 的路由和实际行为，再做可逆剪枝。精选与 Plugin 分发并未改变旧版本机 80 项安装快照；不得声称客户端当前仅加载这十七项。

[精选清单](skills.yaml) · [历史盘点](curation.yaml) · [路由测试](../tests/core-routing.md) · [统一更新 SOP](../docs/skill-lifecycle.md)

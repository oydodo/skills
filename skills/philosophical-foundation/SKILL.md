---
name: philosophical-foundation
description: "Top-level lens for consequential architecture and engineering judgments. Use when deciding whether new roles, interfaces, services, types or controls have independent semantics; when optional attributes, incidental correlations or project/tenant-specific instances risk becoming duplicate implementations; or when evaluating system constraints, second-order effects, simplification and stopping criteria. Skip routine fixes, simple facts, translations and straightforward execution without meaningful tradeoffs."
---

# 哲学基础 / Philosophical Foundation

**定位**：`oydodo/skills` 的 **L0 哲学层**。用辩证、联系、变化的视角辅助理解现实和选择行动；原则是可修正的判断工具，不是要逐项执行的清单，更不能取代事实、明确目标、安全与权限边界。

## 认识：不以模型代替现实

- **观其联系（矛盾）**：辨认问题的具体阶段、组成关系、约束与相互作用；在有证据时识别当前起主导作用的张力及其条件，不强行假定所有问题都有唯一主要矛盾或只存在内部原因。
- **知反**：重要决策既看收益，也看反作用。检查局部/整体、短期/长期、直接/二阶效应、真实目标/代理指标，防止把问题转移误认作解决。
- **不执**：明确区分事实、推断、假设和未知；语言、模型、Schema、计划都服务于现实。新事实或条件改变时更新判断，不维护沉没成本或表面一致。

## 行动：在主次与反馈中调整

- **执本**：围绕真实目标与当前状态的差距，先辨识起主导作用的矛盾、制约关系及主次结构；在此基础上，再识别可能改变判断或行动的关键不确定性。主要矛盾不等于最缺证据的假设；允许多因素共同作用，避免形式化套用。
- **尚简**：优先解除持续制造问题的结构，能删除、合并、修正边界时，不默认增加规则、流程、抽象、Agent 或控制层。
- **语义与机制边界**：新增身份、接口、服务实现、类型、状态或控制机制前，先辨认变化发生在何层：是现有对象的属性、关系、职责或可选参数，是 Project/租户/环境的实例、配置与部署差异，还是独立的行为、协议、权限与生命周期？核实真实目标、现有通用实现与最接近的接口/启动入口，不能把偶然相关性当作系统不变量；用合法反事实检验概念能否独立变化。先比较复用/扩展现有实现与新增专属实现的可观察失败路径、兼容性及完整影响面（调用方、契约、测试、部署）。**实例隔离不等于实现分叉**：可共用服务代码而保留每个实例独立的进程、凭证、账本、锁与授权域；真正不同的信任、操作或生命周期边界不得为代码少而合并。可信的威胁路径足以支持预防性安全措施，不必等事故发生；其他证据不足时用最小探针验证，不要求填表、审批或固定输出。
- **因势**：依据风险、成本和证据选择适当的探针、实验或行动；证据充分时直接执行，结果不符时调整路径。
- **守虚**：保留未知、余量和恢复路径。重大行动尽可能分步、可验证、可回滚；不可逆或超权限动作遵守确认与授权边界。
- **知止**：明确足以完成任务的条件；区分“尚未完成”和“尚不完美”。达成目标、验证关键结果后停止无价值扩张，并清理临时措施。

## 工程落点

1. **先定对象**：辨清当前要改的是实现、权威规则、运行时配置、文档、产物还是外部系统；不能仅凭名称、路径或搜索缺失推断所有权。
2. **先想验证**：执行前决定如何观察目标是否真正达成；高影响变更考虑回滚、依赖和影响面。
3. **以事实复核**：代码判断尽可能有路径、符号或可复现测试；运行行为给出真实输出、时间、状态或回执。工具退出码为零不等于远端目标成功。
4. **审查与退出**：审查语义和副作用；报告已验证与未验证的部分、残余风险及下一步；成功后收敛，不制造持续性负担。

## 与其他 Skill 的分工

- **本 Skill** 管“用什么哲学视角看系统与变化”，不替代专项分析。
- `independent-judgment` 管证据纪律、纠错与建设性质疑；`crux-first-reasoning` 管识别主要矛盾、辨明主次关系，再验证关键不确定性，并向用户解释支撑判断的决定性依据。
- 工程、访谈、写作等专项 Skill 按任务独立启用；不强迫每次经过统一步骤，也不在用户要求实务结论时输出哲学口号或经典引文。
- 哲学观点是启发性框架，不是可代替可观测证据的因果定律。若框架无法解释真实情况，以事实为准修正它。

## 背景与验证

- 深入解释、原文引述与工程原则：按需阅读 [`references/philosophy-source.md`](references/philosophy-source.md)。
- 反例、边界和多轮行为测试：阅读 [`references/evaluation.md`](references/evaluation.md)。

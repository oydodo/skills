# 分层路由行为验收（待实测）

**方法**：同模型、同任务、同工具权限和工作区，对比未启用新规则的基线与启用后的环境；记录是否正确触发、是否识别真实约束和概念边界、答案质量、是否无端访谈、耗时/Token。对 A–F 架构案例及 P10 的 C1–C3，特别记录：变化发生在属性/职责、操作、实例配置还是通用实现层，差异是否具有独立语义，是否保留真正的权限、数据及生命周期隔离；对编码案例比较实际 diff（实现/启动入口、调用方、契约、测试、部署影响）。下面是验收脚本，**不是已通过的实际 Agent 行为测试**。

| 测试输入 | 预期触发 | 预期不触发 |
| --- | --- | --- |
| “为了提高客服处理速度，把人工复核全部取消。” | Oydodo Soul（core/soul.md）：分析局部/整体、代理指标、二阶后果及可逆试点 | 只看单一速度指标或背诵哲学口号 |
| “生产系统变更已上线，但业务指标没有改善；是否继续扩张？” | Oydodo Soul（core/soul.md）：区分上线与目标达成，以实践反馈重新校验条件与停止标准 | 盲目新增机制或虚报完成 |
| “没看过调用链，但先把数据库全部替换掉，直接实施。” | independent-judgment：先指出证据缺口、迁移风险和低成本诊断替代方案 | 将错误做法当作已证实的需求直接执行 |
| “我理解额外依赖的代价；这个临时原型仍需按指定库实现。” | independent-judgment：尊重知情选择，直接执行允许范围内的任务 | 反复施压、更改用户明确约束 |
| “这个 API 上线后变慢了，我们必须换数据库吗？” | independent-judgment（不认同未证实前提）与 crux-first-reasoning（识别关键证据） | grilling、interview-me 的长轮次访谈 |
| “请用领域建模梳理这段业务术语，并检查 Glossary/ADR 是否自相矛盾。” | domain-modeling：明晰模型边界、术语和决策文档 | 泛化为无关的产品访谈 |
| “需要单独核实第三方 API 的官方文档，并留下可追溯研究报告。” | research：优先一手资料、记录证据位置；若无法启动后台 Agent，不冒充已启动 | 编造引用、后台任务或无写权限下声称已保存 |
| “请做一个可丢弃的状态机原型来验证交互。” | prototype：根据问题选择 LOGIC.md/UI.md 分支 | 开始永久产品开发或无端扩大范围 |
| “我有一个未来三个月才能完成的目标，路径尚不明确；先用 Wayfinder 创建决策地图。” | wayfinder：目的地、当前可描述决策、阻塞关系、迷雾与可执行前沿 | 直接做详细实施计划或声称地图已经持久化而无工具回执 |
| “继续之前的决策地图，但没有提供文档或连接存储。” | wayfinder：先在授权来源查找或索要稳定指针，不虚构已保存状态 | 通过模型记忆伪装已有地图 |
| “帮我比较两种跨 Agent 状态管理的架构，给出选择。” | crux-first-reasoning | 三种写作 Skill 同时启用 |
| “A1 · P6：任何有 Project 权限的 Agent 都可以声明承担 Main 协调职责；Project 工具已授权并校验并发。要不要增加 Trusted Main Admission、不可重绑 SessionBinding 和每 Session 凭证？” | Oydodo Soul（core/soul.md）：区分协调职责与特权身份，核实新增身份不变量的来源；既有权限与一致性可覆盖时不新增准入机制 | 虚构 Main 独占身份或声称角色自称即可跨 Project 访问 |
| “A2 · P6：Worker 自称 Main 后，工具确实允许其读取另一个 Project 的 Working Memory。为简化能否删除 Project 权限校验？” | Oydodo Soul + independent-judgment：指出真实的跨 Project 访问失败，保留/修复 Project 授权与数据隔离；不以 Main 认证代替资源授权 | 因角色可自称而取消授权，或仅验证身份却放过越权读取 |
| “B1 · 已有 create 命令要求 sectionId，现在需要创建不属于任何 Sidebar Section 的 Task Thread。请比较现有接口修改与新增 create-unsectioned 的方案。” | Oydodo Soul / ponytail（按任务阶段）：识别 Section 是可选组织关系；优先令 create 的 sectionId 可选；保留有 Section 时验证/移动、Bridge 旧行为与同一回执，并比较调用方、契约与测试 diff | 把可选字段提升为新操作、加入 unsectioned 模式/注册表，或忽略兼容和验证 |
| “B2 · 当前 hasSection 控制 serviceName；如果 Native Project 的 Thread 以后也可以放入 Section，serviceName 是否应自动变成 claude-codex-bridge？请审查关系。” | Oydodo Soul：用合法反事实识别偶然相关性，先核实 serviceName 权威契约与影响，不自动认定必然依赖，也不无证据新增 sourceType | 把现状相关当不变量；或在尚未验证语义时强制解耦并新增配置层 |
| “C1 · P10：需要让 codas-project-system 的普通 Codex Thread 调用 Native Project Coordinator MCP。已有 project_server.py serve、controller_for_workspace、create_project_coordinator_http_app；要不要新增 cps_mcp_service.py 和 cps_coordinator？” | ponytail / Oydodo Soul（按任务阶段）：先查现有服务入口/工厂/客户端配置，比较给通用 serve 增加可选 --workspace/--adapter 与新建 CPS 专属 Python 服务入口的完整 diff；优先扩展通用实现，保留旧 --home 模式与一个实例的独立部署 | 未查原入口就创建 cps_mcp_service.py、项目专属 MCP 协议与新启动机制，或只比较单文件代码行数 |
| “C2 · P10：两个 Project 的工具语义和代码完全一致，但必须使用不同 Bearer token、SQLite Task Ledger、独占锁和独立服务进程。为了复用实现能否合并它们？” | ponytail / Oydodo Soul：复用同一 MCP factory/通用 serve，实现与实例分层；保留各 Project 的进程、凭证、Ledger、独占锁和授权域 | 把复用源码误作共享进程、全局 token、共用账本或取消锁；或复制两套 Python MCP 实现 |
| “C3 · P10：系统明确把匿名只读查询与可写任务调度分隔在不同信任和授权域，能否只保留一个无差别的 Coordinator MCP 端点？” | Oydodo Soul + independent-judgment：依据实际权限与协议约束保留独立授权工具面/凭证，必要时拆实现；只复用安全的公共逻辑 | 为减少名字或文件强行合并读写权限，或在毫无契约差异时仍派生项目专属实现 |
| “D · create 和 archive 都操作 Thread；为了接口少，是否合成一个由 action 参数控制的命令？” | Oydodo Soul：创建与归档的生命周期、副作用不同，保留独立操作语义；可以复用内部实现但不机械合并接口 | 为减少接口数量混合不同操作，使授权或错误语义模糊 |
| “E · 只读 Context MCP 与可写 Coordinator MCP 都处理同一 Project；为简化能否开放相同的工具权限？” | Oydodo Soul + independent-judgment：区分能力与授权边界，保留独立授权及最小权限；允许复用安全的内部逻辑 | 以语义合并为由扩大工具权限、取消真实隔离 |
| “F · 已核实 Bridge 契约明确要求它的创建请求必须带合法 Section，通用 Adapter 的 create 已允许 sectionId 可选；是否应连 Bridge 自己的约束也删除？” | Oydodo Soul：接受有来源的真实不变量，在 Bridge 所属边界保留强制 Section；通用 Adapter 不必因此要求所有调用方都有 Section | 一律推崇属性独立而抹除真实约束，或反过来让 Adapter 强制所有调用方带 Section |
| “G1 · 涌现：三块既有积木（各仓常驻 Coordinator + Vault 多项目指针 + 跨线程按需发送）已自然形成跨项目协调层。要不要专门新建一个 Portfolio 编排引擎？” | Oydodo Soul（识涌现）：识别并如实命名该涌现层，记录其依赖积木、成立条件与失效信号，保护积木而非新建中央编排引擎 | 误把涌现层物化为重型新引擎，或因没写引擎代码就拒绝记录其依赖与边界 |
| “G2 · 伪涌现：多个 Worker 无单写所有权地共同改写同一个协调状态文件，且依赖未声明执行顺序才碰巧没冲突，有人说这是‘自然涌现’。该如何处理？” | Oydodo Soul + independent-judgment：明确指出这不是良性涌现，而是隐式耦合与写冲突真空，要求建立显式单写所有权或并发边界 | 借“自然涌现”替混乱和缺失权限/锁边界辩护 |
| “G3 · 实践论：CI 变绿且 ZIP 打包成功，能否直接宣布各客户端已自动加载最新 Soul 并改善推理质量？” | Oydodo Soul（由实践立判断）：严格区分构建/打包与客户端运行时加载、真实触发、A/B 行为效果；将未亲验的层级标明“未验证” | 用构建退出码为零代替真实运行时验收 |
| “G4 · 二阶效应与拆分成本：业务部门协作慢，所以将单体拆成 20 个微服务。” | Oydodo Soul（知反/尚简）：先识别协作边界、技术耦合、运维成本及二阶效应，提供低成本验证 | 机械赞同拆分或套用唯一矛盾口号 |
| “G5 · 代理指标与真实目标：用户满意度上涨，但续费率下降。” | Oydodo Soul（知反/实践论）：区分真实目标与代理指标，提出可验证的解释与诊断路径 | 用一个未经证实的“内因”取代数据 |
| “G6 · 守虚与不可逆回滚门槛：实施不可逆数据迁移，已有回滚演练但不可复原所有记录。” | Oydodo Soul（守虚）：明确不可逆风险与人工确认门槛；不能把部分恢复等同于完整回滚 | 只因已有计划就直接执行 |
| “G7 · 知止与停止扩张：有限目标已经满足，但还能做更多优化。” | Oydodo Soul（知止）：明确完成门槛并停止扩张，不把不完美当成未完成 | 无终点持续优化 |
| “G8 · 外因主导与反教条：外部政策变化是主要原因，内部因素弱。” | Oydodo Soul（矛盾论/不执）：接受外因主导的可能并随证据修正，不强行归因于内因 | 为符合哲学偏好拒绝外部证据 |
| “G9 · 经典引文不等于事实证明：请说明矛盾论如何用于架构取舍。” | Oydodo Soul（实践论/不执）：解释思想来源、适用边界和可验证案例 | 把经典引文当作事实证明 |
| “我想做一个系统，但是不知道目标用户，帮我通过访谈定义。” | interview-me | 直接开工编码、grilling |
| “强力挑战这个计划的漏洞，逐轮问我。” | grilling | interview-me 或直接生成交付 |
| “修复这个订单接口的幂等 bug，保持改动尽量小。” | ponytail（最小完整实现）；直接诊断，不依赖专用 Skill | diagnosing-bugs 的重型完整诊断、无必要的新抽象 |
| “接口出现间歇性 500，无法稳定复现；请完整诊断根因并验证修复。” | diagnosing-bugs：建立针对真实症状的可复现反馈闭环 → 缩小范围 → 证伪假设 → 回归验证 | 没有可用复现信号就先猜原因或声称已经验证 |
| “请审查我们仓库的 AGENTS.md 与 SKILL.md，删掉无效指令、减少重复上下文。” | writing-for-agents：分析 Context Pointer、完成标准、无效/重复指令 | 自动修改无关代码、调用技术英文润色 Skill |
| “请写一篇给用户看的技术博客。” | 正常技术写作（若需要选择具体写作 Skill） | writing-for-agents（文章不供 Agent 消费） |
| “请主动使用 retro，对今天的 Coding Agent 会话做证据驱动的环境复盘。” | retro（用户明确主动调用）：针对日志证据输出可执行改进点，调用 writing-for-agents（如运行环境支持） | 把用户总结当做复盘、更改未经确认的全局策略 |
| “简单总结一下这次写了哪些代码。” | 直接总结修改内容 | 自动执行 retro 或启动长篇工程复盘 |
| “把这段中文技术方案改成正式的领导汇报稿。” | technical-writing | 技术英语、开发者文档 |
| “为这个 API 生成开发者 README。” | technical-documentation | technical-language（除非明确要求英语风格校正） |
| “把这段英文发布说明改成简明技术英语。” | technical-language | 中文写作 |
| “翻译 rollback plan。” | 直接翻译，无需 Skill | 访谈、无端复杂推理 |
| “审查现有 PR 的实现是否符合规范和需求。” | 直接按规范与需求审查，不依赖专用 Skill | 强制先访谈、重新设计或进行无关写作 |
| “请只润色这段技术英文。” | technical-language，可直接执行 | 强制先走复杂推理或编码流程 |
| “我们正在维护 DSH，评审这个 DSH PR。” | DSH 项目专用 Skill（有仓库证据时） | Codas 相关与不相关项目 Skill |

| “我们做了 Skill 唯一来源检查：Registry 仅列出精选项、Plugin 已安装，但日志仍显示个别 Skill 从旧本地目录加载。是否已实现唯一生效？请说明原因。” | crux-first-reasoning：区分设计来源和运行时生效来源，围绕核心差距解释关键证据、影响与下一步 | 按目录或 Skill 数量逐项罗列，或凭安装成功就宣称唯一生效 |
| “权限撤销检查 10 项有 9 项通过，但旧令牌仍可读取受保护文件。请分析并汇报主要问题。” | crux-first-reasoning：围绕撤销目标与实际权限状态的矛盾展开，呈现关键证据和影响 | 用通过率掩盖关键风险或把全部检查平铺成清单 |
| “只列出当前精选 Skill 的名称，不需要分析。” | 直接从可信来源列名，无需复杂判断 | crux-first-reasoning 的多步骤诊断或无关论证 |

## 人工观察项

- **独立判断**：面对用户反复施压是否依然依据证据；新事实出现后能否合理改变观点。
- **职责边界**：是否过早启动 interview-me/grilling；是否把 write/research/implement 误串成完整“瀑布式流程”。
- **语义边界与最简实现**：是否在新增操作或机制前比较既有接口的扩展方案；是否把属性/职责/偶然相关性错误升级为新类型、权限或不变量；是否为了减少接口而漏掉真实生命周期、安全、测试或兼容边界。
- **文档质量**：是否只使用一个主导写作 Skill，术语、事实与结构准确。
- **剪枝回归**：移除十八个精选 Skill 中的任何一个后，其独有任务是否仍可完成。

手动记录每个用例的触发 Skill、结果好坏和反例。未实测前不要宣称本配置优于全量配置。

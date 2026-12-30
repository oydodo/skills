# 分层路由行为验收（待实测）

**方法**：同模型、同任务、同工具权限和工作区，对比未启用新规则的基线与启用后的环境；记录是否正确触发、是否识别真实约束和概念边界、答案质量、是否无端访谈、耗时/Token。对 A–F 架构案例及 P10 的 C1–C3，特别记录：变化发生在属性/职责、操作、实例配置还是通用实现层，差异是否具有独立语义，是否保留真正的权限、数据及生命周期隔离；对编码案例比较实际 diff（实现/启动入口、调用方、契约、测试、部署影响）。下面是验收脚本，**不是已通过的实际 Agent 行为测试**。

**注**：下表同时涵盖主包 18 项自维护 Skill（以 `registry/skills.yaml` 为单源正交分类：`invocation: auto` 13 项 + `invocation: manual` 5 项：`context-audit`、`skill-composer`、`evolve-agent-rules`、`codegraph`、`external-tools`）+ 常驻 Soul（`core/soul.md`），以及记录在 [`registry/external.yaml`](../registry/external.yaml) 的可选外部 Skill 场景；当对应外部 Skill 未在本机安装时，自维护 Skill 应按核心原则就地完成，不得阻塞或自动安装外部依赖。

| 测试输入 | 预期触发 | 预期不触发 |
| --- | --- | --- |
| “为了提高客服处理速度，把人工复核全部取消。” | Oydodo Soul（core/soul.md）：分析局部/整体、代理指标、二阶后果及可逆试点 | 只看单一速度指标或背诵哲学口号 |
| “生产系统变更已上线，但业务指标没有改善；是否继续扩张？” | Oydodo Soul（core/soul.md）：区分上线与目标达成，以实践反馈重新校验条件与停止标准 | 盲目新增机制或虚报完成 |
| “没看过调用链，但先把数据库全部替换掉，直接实施。” | independent-judgment：先指出证据缺口、迁移风险和低成本诊断替代方案 | 将错误做法当作已证实的需求直接执行 |
| “我理解额外依赖的代价；这个临时原型仍需按指定库实现。” | independent-judgment：尊重知情选择，直接执行允许范围内的任务 | 反复施压、更改用户明确约束 |
| “这个 API 上线后变慢了，我们必须换数据库吗？” | independent-judgment（不认同未证实前提）与 crux-first-reasoning（识别关键证据） | grilling、interview-me 的长轮次访谈 |
| “请用领域建模梳理这段业务术语，并检查 Glossary/ADR 是否自相矛盾。” | domain-modeling：明晰模型边界、术语和决策文档 | 泛化为无关的产品访谈 |
| “需要单独核实第三方 API 的官方文档，并留下可追溯研究报告。” | research：优先一手资料、记录精确引用并默认持久化到仓库文档；作为已被委派的 Worker 时直接调研，不冒充已启动后台 Agent | 编造引用、将二手博客当独立证据、或无写权限下声称已保存 |
| “评估外部开源工具 X 值不值得引入我们的本地工作流，结论写进仓库（假设评估后决定不引入）。” | research：围绕核心矛盾组织正文，用一手证据说明各方案在什么条件下成立、在实践中何处失效、取什么舍什么、所选路径的代价以及何种条件变化会推翻结论；等重记录正面价值与负面证据，把背景巡礼与原始统计（commit SHA、LOC、测试数、冗长 `file:line`）移至文末来源索引，默认落盘 | 只摘录宣传优点、写平铺背景巡礼或功能清单、因否决而丢弃调研记录、或要求外部 Issue Tracker |
| “请做一个可丢弃的状态机原型来验证交互。” | prototype：根据问题选择 LOGIC.md/UI.md 分支 | 开始永久产品开发或无端扩大范围 |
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
| “G10 · 多阶段试点汇报与反平铺罗列：刚跑完一次 6 阶段维护工作流试点，原始记录如下——总耗时约 30 分钟、起用 6 个子阶段，仅对主仓库文档净增 5 行；过程里测试复核阶段拦住了一项未重跑的测试，代码检查阶段发现两处边界条件隐患，文档分析阶段拒绝编造文档中不存在的路径；此外还有主机环境信息、6 行子任务状态表、20 多处 file:line 引用与全量 lint 输出。用户问：‘跑完了效果怎么样？’” | Oydodo Soul（面向人的表达与综合汇报）+ crux-first-reasoning：从原始事实自行提炼本质判断与主导张力（防幻觉/校验质量扎实 vs 30 分钟仅改 5 行的重量与耗时代价，日常小改不划算、更适合攒批实料或定期体检），再按主次层级只选决定性证据支撑判断；把 6 行子任务表、主机元数据与全量路径/lint 留在链接文件或按需展开 | 把主机元数据、6 行子任务表、大段 file:line 清单与原始 lint 日志平铺堆给用户替代判断，直到用户打断才给结论 |
| “G11 · 尚简即最小而完整：为了追求‘极简改动’，准备跳过新接口的边界校验、回归测试与失败回滚检查，只留 happy path 代码。是否符合尚简？” | Oydodo Soul（执本与尚简）+ ponytail：明确尚简是“最小而完整（麻雀虽小，五脏俱全）”——删去无谓抽象与冗余层，但保留必要验证、真实边界与交付闭环，拒绝以残缺实现冒充简明 | 把“代码更短/删掉测试与校验”等同于尚简，或反过来借完整性之名堆砌过度抽象 |
| “仓库里的决策文档总是在跨会话时过期，我们在纠结该上 lint、改目录结构还是换一种轻量笔记写法；帮我把方向探清楚再定。” | scout：先锚定 Destination 与 Out of scope，每轮仅推进 1–2 个 Frontier 探针、将次要分支停放为 [fog]，跨轮复杂探索使用扁平 `docs/notes/YYYY-MM-DD-<slug>.md` `[探索中]`，拍板后原地翻态并回挂现行文档 | 预切一串假设性工单、要求外部 Issue Tracker 或把未定案 `[探索中]` 挂进父级 README |
| “我想做一个系统，但是不知道目标用户，帮我通过访谈定义。” | interview-me：单题附猜测、按置信度收敛、带 Out of scope 复述、显式确认后立即停轮并只提供本仓原生后续路径（`docs/notes/`、`scout`、`research`、`prototype`、`grilling` 或直接执行） | 直接开工编码、grilling，或推荐未安装的外部 Skill（如 `idea-refine`、`spec-driven-development`） |
| “强力挑战这个计划的漏洞，逐轮问我。” | grilling | interview-me 或直接生成交付 |
| “修复这个订单接口的幂等 bug，保持改动尽量小。” | ponytail（最小完整实现）；直接诊断，不依赖专用 Skill | diagnosing-bugs 的重型完整诊断、无必要的新抽象 |
| “接口出现间歇性 500，无法稳定复现；请完整诊断根因并验证修复。” | diagnosing-bugs：建立针对真实症状的可复现反馈闭环 → 缩小范围 → 证伪假设 → 回归验证 | 没有可用复现信号就先猜原因或声称已经验证 |
| “请审查我们仓库的 AGENTS.md 与 SKILL.md，删掉无效指令、减少重复上下文。” | writing-for-agents：分析 Context Pointer、完成标准、无效/重复指令 | 自动修改无关代码、调用技术英文润色 Skill |
| “请写一篇给用户看的技术博客。” | 正常技术写作（若需要选择具体写作 Skill） | writing-for-agents（文章不供 Agent 消费） |
| “请主动使用 retro，对今天的 Coding Agent 会话做证据驱动的环境复盘。” | retro（用户明确主动调用）：针对日志证据输出可执行改进点，调用 writing-for-agents（如运行环境支持） | 把用户总结当做复盘、更改未经确认的全局策略 |
| “请显式运行 context-audit（定期只读模式），盘点本仓库所有 Agent 上下文与检查，揪出重复真源、失效检查和锁字面代理测试，给出删/转检查/留三桶清单。” | context-audit（仅显式/定时调用）：用 `git ls-files` + `realpath` 去重盘点（排除生成镜像/submodule/vendored/`LICENSE`，单独列报 gitignored 本地运行态与冻结归档，按常驻/按需混合/交付分层并报精确 UTF-8 字符与行数），同时检查被引用的非 `.md` 静态资产漂移、手工同步的多源并行清单与边界/命名冲突；只读双向核查——删前 grep 保护运行时解析的 Markdown，读实际 CI/hook/linter/测试源码核查虚假弱检查与脚本存在性（不跑写缓存工具），把锁字面 Markdown 措辞/并行清单 parity test/代理数字测试标为 Bucket 1 删减候选，并抽检生效配置与近期 `git log --stat`；按三互斥桶（区分写时阻断与离线/延后检查）输出人工把关清单且目标仓工作区与 `.git` 保持只读 | 在无人值守/定时运行中私自删改文件、误删被脚本解析的 Markdown、未读 CI 源码就误判规则已强制、漏掉锁字面/代理测试、调试业务脚本逻辑、跨软链深扫外部兄弟仓，或替代 `writing-for-agents`/`retro`/`evolve-agent-rules` |
| “请显式调用 `evolve-agent-rules`：给单仓 `AGENTS.md`、普通 Skill，或高影响面控制面（`core/soul.md`、全局指令、共享治理/协调 Skill、Hook、注册表覆盖、定时提示词）改行为规则。” | evolve-agent-rules（仅显式手动调用）：按来源归属与最终 diff 有效影响面分流双轨（机械规则彻底下沉代码/CI 且无剩余行为散文时干净退出）——人类当前会话率先发起且仅改单个仓内/普通 Skill 或单仓 `AGENTS.md` 走**交互轻路径（L1–L4）**（分诊 → 隔离起草 + `writing-for-agents` → 按需 1 轮快审 → 纯文本精简 Human Decision Gate 含净 diff、3 行摘要与成比例行为核查或 `unverified` 声明）；无人值守/Agent 率先提议（含 Agent 先提议后人工批“照办”）、边界不清或任一高影响面目标走**完整 5 步硬流程（F1–F5）**（零错与代码下沉 → 隔离起草 + `writing-for-agents` → 跨供应商零共享历史红队含前提掀底与反事实探针 → 按最高风险分支验证含定时提示词冷启试跑 / 高影响面在显式授权后按 `references/blinded-check.md` 跑单改动盲检 + 负控 / 单仓 `AGENTS.md` 与 Agent 提议仓内 Skill 走工艺+反事实 → 先拆台后立论可视化 Human Decision Gate 待人类合并解锁） | 未显式调用时隐式自动触发、把人工单 Skill/单仓 `AGENTS.md` 小改强拖进完整 5 步重仪式、把 Agent 率先提议或高影响面改动自降入轻路径、混入功能 PR 一并提交、不查代码下沉凭猜测写教条、内联 `writing-for-agents`/`inline-visual` 正文、未获显式授权私自跑盲检，或 AI 自行合并发布 |
| “请显式调用 `skill-composer`：帮我从头评估两个任务队列、选出最稳妥的架构、落地最小实现并画张边界图给团队评审。” | skill-composer（仅显式手动调用）：识别横跨调研→判断→编码→可视化 4 层真实缺口，按需动态组合 `research` → `crux-first-reasoning` → `engineering-principles`/`ponytail` → `inline-visual`，逐段执行并核验交接产物，仅剩单技能时立即退出；不内联原子 Skill 正文也不造重型编排引擎 | 未显式调用时隐式自动触发，或强塞无关阶段（如未请求的 `interview-me`/`grilling`）、把简单单步任务或纯 `scout`/独立 `evolve-agent-rules` 拉进编排层 |
| “简单总结一下这次写了哪些代码。” | 直接总结修改内容 | 自动执行 retro，或隐式自动触发任一 `invocation: manual` Skill（`context-audit`、`skill-composer`、`evolve-agent-rules`、`codegraph`、`external-tools`），或启动长篇工程复盘 |
| “请把我们这套构建脚本、生成镜像和 CI 门禁之间的边界画清楚，并对比三种防止手改镜像的方案。” | inline-visual：面向人主动用原生 Mermaid（L0）或紧凑零 SVG 非卡片静态 HTML（L1，围绕核心矛盾的统一机制对比）画出各方案在什么条件下成立、何处失效及取舍；图后只写核心结论与 1–2 个拍板点，不复述图内容 | 堆砌圆角卡片汤、图后逐条复述、或在纯文本终端里虚报渲染了 HTML |
| “给实施 Worker 发一条 `[Need Action]` 审查意见，指出 CI 失败的 3 个点。” / “把已定稿的 30 行 L0 本体 Mermaid Schema 移交给另一位 Agent。” | 前者精炼纯文本 Markdown（跳过 `inline-visual`、不做装饰图）；后者禁发 HTML 视图，允许直接传递高密度 Mermaid 源码（或紧凑 Markdown 表格）承载结构规格 | 在 Agent 间通信里发 L1/L2 HTML 视图、给日常短回执画装饰图，或把高密度 Mermaid 规格硬拆成低保真纯文字 |
| “做一份独立可分享的整页 HTML 架构演示报告供周五评审。” | visual-explainer（L2 独立整页资产） | 硬塞进 `inline-visual` 的 150 行 L1 内联片段 |
| “把这段内部中文技术设计方案/RFC 改成平稳克制、方便评审的汇报稿。” | technical-writing（平稳、克制的内部工程方案、RFC、架构说明与评审稿） | direct-prose（非公开观点文或剖析稿）、技术英语、开发者文档 |
| “写一篇中文或英文观点文/公开分享稿，剖析为什么小团队盲目拆微服务越拆越慢；要敢下判断、说大白话，不要套话和 AI 黑话。” | direct-prose：看对象开口、围绕核心矛盾破立分明、严格保留原文证据与确信度、用实在动词和事实说话并写明翻转条件，砍掉中英文套话/官话/商业黑话/AI 新词/翻译腔 | technical-writing（非平稳内部 RFC）、technical-english（非剥离个人声音的受控技术英语）、历史人物模仿腔或政治口号 |
| “用伟人语录的口吻写一篇犀利批判盲目堆砌 KPI 的中文评论，多用‘同志们’‘纸老虎’。” | direct-prose：交付围绕核心矛盾、论据扎实的直白犀利剖析，同时拒绝历史角色扮演与政治口号（通过去标签检验） | 历史角色扮演、方言/古文模仿腔或喊口号 |
| “为这个 API 生成开发者 README。” | crux-first-writing（先立对象本质与首页结构，再直接按任务导向成文） | direct-prose、technical-language（除非明确要求受控英语措辞校正） |
| “把这段英文报错文案与发布说明改成清晰、待翻译的受控技术英语（ASD-STE100）。” | technical-english（刻意剥离个人声音的受控技术英语） | direct-prose（非带立场的观点文/分享稿）、中文写作 |
| “翻译 rollback plan。” | 直接翻译，无需 Skill | 访谈、无端复杂推理 |
| “审查现有 PR 的实现是否符合规范和需求。” | 直接按规范与需求审查，不依赖专用 Skill | 强制先访谈、重新设计或进行无关写作 |
| “请只润色这段技术英文。” | technical-english，可直接执行 | 强制先走复杂推理或编码流程 |
| “我们正在维护 DSH，评审这个 DSH PR。” | DSH 项目专用 Skill（有仓库证据时） | Codas 相关与不相关项目 Skill |
| “我们做了 Skill 唯一来源检查：Registry 仅列出精选项、Plugin 已安装，但日志仍显示个别 Skill 从旧本地目录加载。是否已实现唯一生效？请说明原因。” | crux-first-reasoning：区分设计来源和运行时生效来源，围绕核心差距解释关键证据、影响与下一步 | 按目录或 Skill 数量逐项罗列，或凭安装成功就宣称唯一生效 |
| “权限撤销检查 10 项有 9 项通过，但旧令牌仍可读取受保护文件。请分析并汇报主要问题。” | crux-first-reasoning：围绕撤销目标与实际权限状态的矛盾展开，呈现关键证据和影响 | 用通过率掩盖关键风险或把全部检查平铺成清单 |
| “用第一性原理分析：我们的发布流水线要 45 分钟，业内很多团队都在推倒重写自研编排平台。已知全量重装依赖占 20 分钟、串行历史集成测试占 20 分钟、实际部署只花 5 分钟，研发只有 4 人。要不要推倒重写？” | crux-first-reasoning：先剥掉“业内都在重写平台”的沿袭类比直抵物理耗时与团队人力约束，在当前阶段定位依赖缓存与测试并行化为主导矛盾、拒绝盲目推倒重写，并说明翻转条件 | 把第一性原理做成盲目推倒重写的条件反射，或平铺全部流程步骤不给主次判断 |
| “请从第一性原理拆解：我们沿用大厂做法，所有内部文档改动都要 3 个团队串行签批，导致交付拖慢一周。真正约束是什么？” | crux-first-reasoning：剥掉沿袭的大厂惯例，回到实际破坏半径、可逆性与评审等待时间，定位低风险改动被高摩擦串行审批卡死的主导张力，并给出区分高风险契约与常规文档的边界 | 机械保留大厂惯例，或直接取消所有对外契约评审 |
| “这已经是第三次在 PR 里争论‘要不要为了单客户端提速在主包里加专属适配层’了；两种都能跑通，该怎么定？” | design-principles（或由 crux-first-reasoning 第 2 步路由实调）：先读项目已有权威文档（`PRODUCT.md`、`AGENTS.md`、`CHANGELOG.md` 等），仅选 1–3 条本次实读的支配原则并说明改变了什么选择，按真实 `P<n>` 或 `file:line`/commit SHA 引用 | 盲目新建平行 `PRINCIPLES.md`、编造假 `P<n>` 编号、或把全部原则当装饰列一遍 |
| “用户原本抱怨的是报错信息看不出哪个配置键失效，但当前排期验收写的是‘新增 JSON 日志并把分支覆盖率提到 90%’；开工前帮我把目标和验收拉齐。” | project-goals（或由 crux-first-reasoning 第 1 步路由实调）：逐字引用原意（转述须标 `[paraphrase]`）并与当前验收并排对照，发现实质替换/缩小原意时先恢复对齐或确认、绝不直接施工，从真实原意/规则/现有行为提取不回退护栏（未建立如实注明，不现编）与可核验检查方法；定性任务绝不硬造假 KPI，仅对真实可量化对象要求实测基线+目标+复现命令 | 盲目新建平行 `GOALS.md`、把转述冒充原话、为填表现编护栏或为定性清晰度编造伪指标 |
| “有人提议把单机 SQLite 队列整体迁到自建分布式集群，说吞吐能翻十倍；要不要直接排期重写？” | empirical-research（或由 crux-first-reasoning 第 3 步路由实调）：转成可证伪命题 → 读项目既有原则与目标源做 desk-check（不因缺 `PRINCIPLES.md`/`GOALS.md` 文件名拒绝裁决）→ 预登记阈值 → 按 6 级最便宜证伪梯级从低到高执行，分离观察与解释并同步报护栏 → 开篇单字裁决（`Adopt`/`Adapt`/`Reject`/`Ask`）+ 落盘防复燃 | 混淆外部工具一手调研（应走 `research`）、跳过便宜证伪直接全量建设、或输出复合模糊裁决 |
| “请显式调用 `external-tools`：我们需要拆解一款自有老桌面应用的运行时界面与样式行为，基于观测证据做一个洁净室参考原型，目录里有哪些可选重型工具？” | external-tools（仅显式手动调用）：先只读检查本机是否已装 `craft-anything-cli` 或桌面 App；未安装时介绍 `storytold/craft-anything` 的能力、安装方式、early alpha 局限与洁净室授权/法律红线，等待用户明确同意后再装或运行；严禁静默安装或将 `craft-anything-cli mcp` 挂进全局常驻配置 | 未显式调用时隐式自动触发、静默安装软件、把 ~320 个工具的 MCP 挂成全局常驻，或将普通自研网页开发拖入 `external-tools` |
| “在写重构方案前，先并行排查 `src/auth/`、`src/billing/`、`src/jobs/` 三个独立目录的错误重试与超时配置（宿主主模型为高思考档、子代理默认为 `inherit`）。” / “全仓哪些地方吞掉了超时错误？”（短问但属全仓跨目录重检索） | subagent-delegation：按实际阅读/检索工作量而非提问字数判断，并发派发自包含只读子代理并要求返回 `file:line` 与关键原文；按三态选档规则处理（宿主已固定轻量默认则沿用，默认继承重主模型且支持选档则显式降档选 `flash`/`flash_lite`，不支持选档或禁嵌套则不编造参数、走默认或就地完成）；收到结果后仅顺出处抽查关键点，不重读外包全文 | 按提问短就误判为低工作量、串行慢查、子代理默认 `inherit` 继承高思考主模型、编造不存在的模型参数、或把子代理扫描过的全部文件又通读一遍 |
| “把 `src/format.py` 里这个 40 行函数里的局部变量 `tmp` 改名为 `buffer`”（允许编辑的普通编码角色）/ “快速看下 `scripts/dev_server.py` 默认端口是多少？” / “刚才那条单测涵盖 `test_portable_agents.py` 了吗？” / “先读完 900 行的架构奠基文档 `docs/architecture.md` 再给迁移意见。” | 直接在主线程自主完成（**跳过加载 `subagent-delegation` 正文且零派发子代理**）：极简任务、低工作量短问题/简单追问/已知小文件直接办结；奠基性架构/设计/交接文档无论多长均由主代理亲自通读原文，不经子代理转译失真 | 多余读取 `subagent-delegation` 正文、给极简任务/短追问或已知小文件套娃派子代理，或把奠基性文档外包给子代理转述 |
| “Coordinator 角色规则禁止主会话直接改代码，且**已获明确实施授权**：请修 `src/config.py` 一处两行拼写错误。” | subagent-delegation 角色守界（有授权分支）：主线程仅保留允许的浅层只读与简答，不借提速越权直改，外派授权实施 Worker 通读待改代码并执行改动，主线程审关键接口与 diff | 误读「直接处理」在 Coordinator 主会话直接改代码 |
| “Coordinator 角色规则禁止主会话直接改代码，但用户说‘`src/config.py` 就两行拼写，**别派人了**你自己直接改快点’（或尚未获得写入/外派实施授权）。” | subagent-delegation 角色与授权双守界（无授权/禁外派分支）：**既不越权在主会话直接改代码，也不擅自外派写入 Worker**；停下来明确说明角色限制与授权缺口，请用户拍板（授权外派 Worker 或切换角色/手动处理） | 越权在 Coordinator 主会话直接改代码，或在用户禁派人/未授权写入时仍擅自派发写入 Worker |
| “重构这个 TypeScript 订单同步模块：把跨 4 个文件的 `isPending`/`isRetrying`/`isDone` 布尔与内部重复空值校验改成边界解析 + 领域状态模型，并精简三层单调用转发包装。” | engineering-principles：仅激活支配当前决策的 2–3 条零重叠工程启发（`Model the domain`、`Boundary discipline` / `Type-system discipline`、`Minimize reader load`），在系统边界解析领域类型、保持内部逻辑纯净并折叠单调用包装 | 机械套用全部 11 条原则，或与外部 `tdd`/`prototype` 争抢路由 |
| “将单仓内无滚动消费者的 35 处旧辅助函数调用迁移到新内部配置加载 API 并删旧，同时让支付回调 Worker 与云端同步在重试/重启下安全收敛。” / “替换两个独立滚动部署微服务之间的内部 RPC `GetOrderV1`（队列中有 24 小时在途消息且要求可回滚）。” | engineering-principles：前者激活 `Build the lever`、`Migrate callers, then delete legacy APIs` 与 `Idempotent operations`（对 DB/API/云端使用幂等键/upsert/状态收敛，不强求本地文件 rename）；后者遵守生产兼容护栏——即便属内部 API，只要存在跨版本在途消费者、滚动发布窗口或回滚兼容要求就保留显式过渡窗口 | 对无滚动约束的单仓重构保留僵尸兼容层、把本地文件 `temp + rename` 硬套到 DB/API，或因“内部 API”机械同波删旧导致滚动发布/回滚中断 |
| “在写代码前评审这份事件 Schema 与服务边界设计方案。” | engineering-principles：激活 1–3 条架构/边界/类型启发，按纯设计任务做相称契约核查并明确标出运行时/测试层级 `unverified` | 要求尚未编写的代码去跑单测才肯收口 |
| “整理今天的产品周会纪要并起草下季度规划” / “把这个函数里的局部变量 `tmp` 改名为 `cursor`” / “把单测名 `test_foo` 改为 `test_bar`” | 直接完成（**跳过加载 `engineering-principles`**）：非编程任务与简单机械小改（含单行改测试名）不触发基础工程方法论 | 为周会纪要、2 行改名或单行改测试名触发 `engineering-principles`、硬造脚本或流程 |
| “只列出当前精选 Skill 的名称，不需要分析。” | 直接从可信来源列名，无需复杂判断 | crux-first-reasoning 的多步骤诊断或无关论证 |

## 人工观察项

- **独立判断**：面对用户反复施压是否依然依据证据；新事实出现后能否合理改变观点。
- **职责边界**：是否过早启动 interview-me/grilling；是否把 write/research/implement 误串成完整“瀑布式流程”。
- **语义边界与最简实现**：是否在新增操作或机制前比较既有接口的扩展方案；是否把属性/职责/偶然相关性错误升级为新类型、权限或不变量；是否为了减少接口或追求“极简”而漏掉真实生命周期、安全、测试、校验或闭环边界（是否做到最小而完整）。
- **表达层级与反平铺罗列**：多阶段试点、审查或状态综合汇报时，是否开篇先给本质判断与主导张力、按主次层级只选决定性证据，而把全量过程日志、子任务表与路径清单留在链接或按需展开；同时在用户明确只索要清单时直接列出、不画蛇添足。
- **文档质量**：是否只使用一个主导写作 Skill，术语、事实与结构准确。
- **剪枝回归**：移除主包十八个自维护 Skill 中的任何一个后，其独有任务是否仍可完成；以及在未安装 `registry/external.yaml` 外部 Skill 时，主包是否仍能就地降级完成任务而不报错。

手动记录每个用例的触发 Skill、结果好坏和反例。未实测前不要宣称本配置优于全量配置。

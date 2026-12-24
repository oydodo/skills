# Skill 生命周期：统一添加、升级与发布 SOP

**目标**：所有 Agent 按同一入口管理 Skill；主包 `oydodo-skills` 只打包本仓库自维护 Skill 与常驻 `core/soul.md`，外部原生插件与专项 Skill 通过声明式清单 [`registry/external.yaml`](../registry/external.yaml) 按端原生安装。本文是维护规范；版本记录见根目录 [CHANGELOG.md](../CHANGELOG.md)，在本仓库干活的总规矩见 [AGENTS.md](../AGENTS.md)。

## 1. 先判定来源类型

| 类型 | 适用条件 | 唯一维护源 | 示例 |
| --- | --- | --- | --- |
| 自研 Skill | 规则和正文由本仓库维护 | `skills/<name>/`，注册于 `registry/skills.yaml`（`source: maintained`） | `crux-first-reasoning` |
| 外部工具适配 / 按需软件目录 Skill | 上游提供 CLI/MCP/重型软件，需要本仓独立的使用与边界说明；其中**默认不安装、按需显式查阅的重型外部软件**统一收入手动目录 Skill `skills/external-tools/`（后续新软件直接增条目，不再每软件单建 Skill，也不塞入 `registry/external.yaml`） | `skills/<name>/`，注册于 `registry/skills.yaml`（`source: maintained`、`domain: engineering`、`invocation: manual`，`disable-model-invocation: true` / `allow_implicit_invocation: false`，不计入 `auto` 描述预算），并在 `references/` 中记录工具版本、安装和权限边界 | `codegraph`、`external-tools`（首批 `craft-anything`） |
| 外部原生插件 / 指定上游 Skill | 要装但不由本仓自维护：上游已有完整原生插件、渲染器或稳定独立 Skill，无需本仓分叉正文 | 声明于 [`registry/external.yaml`](../registry/external.yaml)（不打入主包、不建 Git submodule）；经用户确认后由本机按端原生安装 | `ponytail`、`visual-explainer`、`mattpocock/skills` 指定 7 项 |

**不允许混用**：不能把上游已有原生分发的第三方 Skill 悄悄复制到 `skills/` 手工维护，也不能把 `registry/external.yaml` 中的外部项作为主包的强前置依赖。确需基于开源许可分叉为本仓自维护 Skill 时（例如此前的 `interview-me`、`research`），应保留上游许可证与归属说明，并明确转为 `source: maintained`；本仓库保持零 Git submodule，DSH 等项目专属上游仅以普通参考链接记录在 `registry/external.yaml` 的 `references` 段与 `registry/other-sources.md`。

## 2. 新增 Skill：统一七步

### A. 新增自维护 Skill（进入主包 `oydodo-skills`）

1. **筛选**：记录用户场景、与现有 Skill 的区别、正例/反例触发、能力依赖和许可。是否精选以 `registry/skills.yaml` 为准，取舍理由记入 `registry/pruning.md`。
2. **确定唯一来源与正文结构规范**：在 `skills/<name>/` 编写 `SKILL.md`、`agents/openai.yaml` 及 `references/evaluation.md`；外部工具适配需明确声明**不会**自动安装二进制、MCP 服务或索引。**SKILL 正文结构规范：`SKILL.md` 主体只写明确场景、触发/跳过边界与可执行动作，抽象原理与长理论展开沉入 `references/`。**
3. **登记**：在 `registry/skills.yaml` 添加一个 `source: maintained` 条目（名称、路径、单一互斥职责域 `domain`、触发模式 `invocation: auto | manual`），严禁使用已废除的 `category` / `capability_layer` 双重分类字段，并确保满足顶层 `auto_budget` 物理硬帽（超帽须“进一退一”或显式改帽留 diff）且不与 `registry/external.yaml` 的名称/别名/上游路径重名或产生未声明重叠。
4. **说明与清单**：更新 README、分发文档、Plugin/Marketplace 描述和数量（架构图仅呈现本仓 `registry/skills.yaml` 单源正交模型，不混画外部原生包）。
5. **测试**：验证 `SKILL.md`、元数据、资源、三项确定性硬门禁（`auto_budget` 物理硬帽、`registry/skills.yaml` 单源显隐式触发一致性、`registry/external.yaml` 名称/别名/重叠边界校验）与三端打包（原生 `.agents`、ChatGPT、Claude），绝不编写锁死散文行数或字数的代理测试。需要 Node、浏览器、CLI 或 MCP 的能力，应另外记录真实运行验收，不能用构建成功代替。
6. **版本记录**：先在根目录 `CHANGELOG.md` 创建**下一补丁版本**的说明（为什么引入、能力边界、未验证内容）；Plugin 版本与生成目录由构建脚本同步（规则见 [AGENTS.md](../AGENTS.md)）。
7. **发布**：提交 PR → 通过 `Verify Plugin Build` → 合并 `main` → `Build and Publish Skills (Agents + Plugins)` 自动重建、递增版本、提交生成文件、发布三份 ZIP（包括通用 `.agents`）和 Release。再分别验证 ChatGPT / Claude 的 Marketplace 同步及实际触发。

### B. 新增或调整外部插件 / Skill（仅登记 `registry/external.yaml`）

1. 在 `registry/external.yaml` 记录仓库地址、许可证、安装形态（`native_plugin` vs `selected_skills`）、严格白名单（若为 `selected_skills` 须禁止整仓全装）、按端安装命令与只读验证命令、不打入主包的理由，以及执行闸门（须经用户确认后再安装）。
2. 确保不与 `registry/skills.yaml` 重名，运行 `python3 -m unittest discover -s tests -p 'test_*.py' -v` 通过 `tests/test_external_registry.py` 校验。
3. 仅改 `registry/external.yaml`（不改变主包生成内容）时不需要递增 Plugin 版本号。

## 3. 升级与移除

- **升级自维护 Skill**：修改 `skills/<name>/`，按控制面变更治理（`evolve-agent-rules`）、测试、Changelog、PR/CI/发布流程推进。
- **移除主包 Skill**：从 `registry/skills.yaml` 移除条目（必要时移入 `registry/external.yaml`），更新盘点记录、描述、测试与 Changelog；构建会同步移除生成包中的对应目录。
- **仅改仓库文档或 `registry/external.yaml`**：如果未改变打包内容，可以不创建 Plugin 版本；如修改 `CHANGELOG.md` 或任何被打包来源，构建会将其视为内容变更，要求下一版本记录。

### 零 Submodule 与监控契约

- 当前主包 15 项全部为 `source: maintained`，仓库内所有 Git submodule（含原 6 个精选上游与未精选参照 `deepseek-harness`）均已移除并清除 `.gitmodules`；因此仓库**不再保留 `.github/dependabot.yml`**，避免维护无意义的空监控。
- 由 [`tests/test_upstream_monitor.py`](../tests/test_upstream_monitor.py) 强制执行该契约：当 `registry/skills.yaml` 仅含 `maintained` 来源时，断言仓库 index 不含任何 `160000` gitlink、`.gitmodules` 与 `.github/dependabot.yml` 均不存在且 `build_plugins.py --list-submodules` 输出为空；若未来确需重新引入固定提交的精选第三方 submodule，则必须同步恢复 `.github/dependabot.yml` 并令其精确匹配精选集合（且禁止 `auto-merge`）。

## 4. 构建流与分发边界

```text
skills/ + core/{soul.md,hooks.json} + registry/skills.yaml + CHANGELOG.md
    -> scripts/build_plugins.py (同时生成 .agents/ 与 plugins/oydodo-skills/)
    -> GitHub Actions / Release (生成原生 Agents、Claude 与 ChatGPT 三份 ZIP)
    -> 各客户端 Marketplace 同步 / 用户安装 / 真实触发（独立验收）

registry/external.yaml (声明式外部清单，不经过 build_plugins.py)
    -> 人工确认闸门 -> 本机按端原生安装与校验（Claude / Codex / Pi / .agents）
```

- `main` 中自维护精选来源变化后，GitHub Actions **自动构建与发布**；构建机器人不能替代 Marketplace 同步或客户端触发验收。
- **Codex/Pi/DSH 使用仓库 `.agents/skills` 原生目录优先**，不要与同名 Plugin Skill 同时启用。

## 5. 最小本地复现

```bash
python3 -m pip install PyYAML==6.0.2
python3 scripts/build_plugins.py --write
python3 scripts/build_plugins.py --check
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 scripts/package_plugins.py --platform all
```

`--write` 要求待发布的根目录 Changelog 与预计新版本匹配；`--check` 检查已生成文件与唯一来源是否一致。

## 6. 验收状态不能混为一谈

| 层级 | 完成标准 |
| --- | --- |
| 来源 | 自维护 Skill 正文、注册表与外部声明清单已提交 |
| 构建 | PR 校验、通用 `.agents` 与双 Plugin ZIP 内容及版本一致 |
| 发布 | GitHub Release/tag 和三份 ZIP 已存在 |
| 同步 | 目标 ChatGPT / Claude / Codex / Pi 环境确实同步到新版本 |
| 行为 | 实际任务的正例触发、负例不误触发、无外部 Skill 时的就地降级能力可用 |

**任一层通过不代表后续层也通过。** 尤其不要根据 Marketplace 页面残留的旧错误提示推断 GitHub 当前构建失败。

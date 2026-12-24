# 构建与打包脚本

本目录的脚本把源头生成为分发产物：从唯一注册表 `registry/skills.yaml`、自维护的 `skills/`、`core/`（以及若配置了精选第三方项时的 `upstream/` 固定提交），生成 `.agents/` 与 `plugins/oydodo-skills/` 两份产物，再打包成三份 ZIP。外部插件/Skill 声明清单 `registry/external.yaml` 不参与主包构建与打包。

- `build_plugins.py`：`--write` 生成产物，`--check` 核对产物和源头是否一致（对 `.agents/skills/` 与按需生成的 `.agents/licenses/` 做全目录核验并保留 `.agents/plugins/`），并同步执行三项确定性机械硬校验：① `registry/skills.yaml` 顶层 `auto_budget` 物理上下文硬帽（`max_auto_skills` 与 `invocation: auto` 折叠后 `description` 总字符数）；② 以 `registry/skills.yaml` 的 `invocation` 为单源强校验 `SKILL.md`（`disable-model-invocation`）、`agents/openai.yaml`（`policy.allow_implicit_invocation`）与双镜像一致，并禁止旧 `category`/`capability_layer` 字段回流；③ 与 `registry/external.yaml` 的名称/别名/上游目录名及未声明重叠冲突校验。`--check-release-bump <BASE_REF>` 核对打包内容相对基线有变化时版本已递增且 `CHANGELOG.md` 存在对应条目，`--list-submodules` 列出要初始化的精选上游（纯自维护主包时输出为空），`--release-notes` 取出某一版的 CHANGELOG 说明。
- `package_plugins.py`：打包通用 `.agents`、ChatGPT、Claude 三份 ZIP。`package_claude_plugin.py` 是只打 Claude 包的旧入口。

## 版本门禁

插件内容一变，`CHANGELOG.md` 最上面必须是下一个补丁版本，否则构建拒绝发布。情景：要求每次分发都带上“改了什么、为什么”（CHANGELOG 0.1.9）。若未来重新引入精选上游 submodule，上游升级 PR 同样受该门禁约束（[Skill 生命周期](../docs/skill-lifecycle.md)）。

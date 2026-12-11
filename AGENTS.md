# 在本仓库干活的规矩

这里的规矩管在本仓库修改 Skill、构建、发布和写文档的活。仓库是什么见 [README](README.md)，方向见 [PRODUCT](PRODUCT.md)，各目录是什么见该目录的 README。

每条规矩都写了它是为什么情景定的。新情况和某条规矩看起来冲突时，先比情景：情景不同，这条规矩管不到；情景相同，才算要推翻它，推翻要讲依据并由维护者决定。

## 动手前

- 说清这次改动服务 [PRODUCT](PRODUCT.md) 里的哪一条；说不清就先问维护者。情景：本仓库在 v0.1.14 时曾花大量工夫做跨平台 Hook 抽象与各端独立适配层，最后被维护者叫停——已有 Plugin Hook 保留即可，不再为 Hook 造跨平台适配层、桥接器或专属 Extension，以免偏离“少而精、跨端复用 `.agents`”的主线。
- 读要改的目录的 README，以及 [CHANGELOG](CHANGELOG.md) 里相关版本写的“为什么”。

## 只改源头

- 源头是 `skills/`、`registry/skills.yaml`、`registry/external.yaml`、`core/soul.md`、`core/hooks.json`、`docs/soul/` 和 `CHANGELOG.md`。`plugins/oydodo-skills/` 和 `.agents/` 下的 `skills`、`SOUL.md`、`SOURCES.md`、`CHANGELOG.md`（以及若存在第三方项时的 `licenses`）都由 [构建脚本](scripts/README.md) 生成。情景：构建会整个覆盖这些目录，手改会丢失，`--check` 也会报不一致（CHANGELOG 0.1.13）。
- `registry/external.yaml` 是外部原生插件与专项 Skill 的声明式清单，不打入 `.agents/` 或 `plugins/oydodo-skills/`；本地 Agent 或维护者在执行任何本机安装/升级命令前，必须先获得用户明确确认。`upstream/deepseek-harness` 仅保留作未精选的 DSH 项目参照，不进入主包也不自动更新。
- 新增、升级、移除 Skill 按 [Skill 生命周期](docs/skill-lifecycle.md) 走。

## 说“做好了”之前

- 合并、CI 通过、发布 ZIP、网页端 Marketplace 同步、Agent 实际触发，是五件不同的事。只报告实际验证到的那一层，其余写“未验证”。情景：构建和 ZIP 都成功过，但客户端是否真的加载、触发并没有测过（CHANGELOG 0.1.8、0.1.13）。

## 记录改动

- 改了会打包进插件的内容，就在 `CHANGELOG.md` 最上面写下一个补丁版本：改了什么，以及当时的情景和理由。构建会检查这一点。
- 一直有效的规矩写在这里或相关目录的 README，不写进 CHANGELOG。

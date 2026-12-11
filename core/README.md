# 常驻 Soul 与最小判断核心

本目录维护唯一常驻 **Soul** 正文及 Plugin 侧可选的本地 `SessionStart` / `SubagentStart` Hook。

- **[`soul.md`](soul.md)**：单源常驻认识与行动底色，融汇三项思想源流——**毛泽东《矛盾论》《实践论》**、**老子《道德经》**、**约翰·霍兰德《涌现：从混沌到有序》**（含语义与机制边界及四类伪涌现护栏）。深度思想源流与原典按需查阅 [`docs/soul/README.md`](../docs/soul/README.md)。
- **[`hooks.json`](hooks.json)**：定义可选、失败放行（fail-open，含 `trap '' PIPE` 忽略管道关闭）的 `SessionStart`（纯文本）与 `SubagentStart`（`hookSpecificOutput.additionalContext` JSON）注入命令，仅供支持 Plugin Hook 的本地运行时读取经构建校验的无 NUL 合法 UTF-8 `core/soul.md`。

**与两个按需判断 Skill 的分工**（详见 [skills/README.md](../skills/README.md)）：
- [independent-judgment](../skills/independent-judgment/SKILL.md)：证据独立、认识诚实与建设性质疑，广泛适用于需要判断的任务，**不是强制分析步骤**。
- [crux-first-reasoning](../skills/crux-first-reasoning/SKILL.md)：复杂判断与检查、调研汇报中，先识别主要矛盾和主次关系，再验证可能改变判断的关键不确定性，并呈现依据与取舍。

**多端承载边界**：
- **Plugin（Claude Code / Codex Plugin）**：构建自动打包 `core/soul.md` 与 `hooks/hooks.json`。它只是辅助判断的轻提示，不是安全控制；文件缺失时静默跳过（fail-open），这种做法不能套用到安全边界上。ChatGPT / Claude 网页端装了 Plugin 也不执行本地 Hook，需要开局生效时可手动将精炼的 `core/soul.md` 粘贴进 Project / Custom Instructions。
- **原生 `.agents`（Codex / Pi / DSH）**：构建将 `core/soul.md` 同步镜像为 `.agents/SOUL.md`（不命名为 `AGENTS.md`，避免覆盖用户已有配置），**不含 Hook 或 Pi Extension**。客户端不会自动发现名为 `SOUL.md` 的文件，本地常驻需挂载到各客户端的全局指令入口（如 `~/.agents/AGENTS.md`、`~/.claude/CLAUDE.md`、`~/.codex/AGENTS.md`、`~/.pi/agent/AGENTS.md`）。

[深度思想源流](../docs/soul/README.md) · [Skill 索引](../registry/skills.yaml) · [剪枝记录](../registry/pruning.md)

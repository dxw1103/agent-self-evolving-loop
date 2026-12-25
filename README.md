# Agent Self-Evolving Loop ｜ 让 AI 少犯同一个错

**[在线体验](https://dxw1103.github.io/agent-self-evolving-loop/) · [下载 Skill ZIP](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop.zip) · [安装](#install) · [English](README_EN.md)**

你说了三次「周报先写结论」，下周还要再说一遍吗？

这个 Skill 会把三次独立纠正整理成一句规则。你点头后，它在接下来的任务里试用。收齐五次明确评分，再由你决定保留还是回滚。

[![点击模拟三份周报的纠错与试跑](docs/demo.png)](https://dxw1103.github.io/agent-self-evolving-loop/)

**试试让它失败。** 在演示里批准规则，连续选五次「重做」，看看它建议恢复什么。网页只用虚构数据，无需登录。

## install

有 Node.js 的用户可在目标项目运行，按提示选择工具。

```sh
npx skills add dxw1103/agent-self-evolving-loop --skill agent-self-evolving-loop
```

也可以[下载 ZIP](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop.zip)，解压后将包含 SKILL.md 的整个 `agent-self-evolving-loop` 文件夹放入技能目录（Codex 可用 `~/.codex/skills/`，Claude Code 可用 `~/.claude/skills/`）。重新打开会话。其他能读写文件的助手可直接读取 [SKILL.md](skills/agent-self-evolving-loop/SKILL.md) 和同目录资源。

**第一次先试一句**，复制到已加载技能的助手里。

```text
用 agent-self-evolving-loop 演示三次周报纠错，停在需要我批准的地方，不写文件。
```

**正式使用**，在你自己的私有工作目录中说

```text
启用 agent-self-evolving-loop，初始化 ./agent-improvement/。记一条教训，今天的周报我把结论移到第一行才采用。原因是读者只看开头。
```

预期得到四份文件和一条 1 分记录，进度 1/3。不要把真实日志提交到公开仓库。在自己的项目中将 `agent-improvement/` 加入忽略列表，或选用项目外的私有目录。

## 日常怎么用

| 你说 | 助手做什么 |
|---|---|
| 用这个 Skill，按已批准规则写本周周报 | 先读同一目录的规则，记录实际触发 |
| 这份直接用 | 记 2 分。改后用 1 分，重做或弃用 0 分。没反馈就跳过 |
| 批准 R1 v1.0 试跑 | 固定原做法与基线，收集五份有反馈的同类任务 |
| 做本周规则复盘 | 最多八行，列出高频纠正、试跑、决定和满 30 天未触发的归档建议 |
| 只读体检 | 按十项检查证据，缺失项标未知 |

同一份稿改三遍只算一次。基线采用最近最多五份可比评分，包含原本就做对的任务。比如之前均分 1.0，试跑拿到 2、1、2、2、2，均分升至 1.8，建议保留。小样本仅供决策，这是[模拟案例](skills/agent-self-evolving-loop/references/example.md)。

## 数据放在哪儿

[四份 Markdown 模板](skills/agent-self-evolving-loop/assets) 分别是使用约定、反馈日志、规则台账和历史归档。你可以直接打开检查。换对话时重新加载技能并指向原目录。没有后台监听、自动定时或模型训练，无需 Notion。已批准的偏好只在助手读取并执行它们时起作用。

[多个助手怎么协作](skills/agent-self-evolving-loop/references/review.md) · [姊妹项目「Notion 多 Agent 共享大脑」](https://github.com/dxw1103/notion-multi-agent-shared-brain) 可用于跨助手交接任务进度。

## 一起来改进

如果它帮你少改了一次稿，欢迎点 **Star**。更想知道哪条规则被你回滚了，欢迎[分享脱敏案例](https://github.com/dxw1103/agent-self-evolving-loop/issues/new/choose)。遇到安装问题，请附工具名、系统和卡住的步骤。

规则迭代思路受 @0xRafy 启发。公开版补充了任务去重、基线计算与只读体检量表。采用 [MIT](LICENSE) 许可。

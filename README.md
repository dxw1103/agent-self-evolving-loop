[![AI Agent 自我进化 · 让 Agent 从你的反馈中持续改进](docs/cover.png)](https://dxw1103.github.io/agent-self-evolving-loop/)

**[▶ 试跑规则](https://dxw1103.github.io/agent-self-evolving-loop/)　·　[新旧盲选](https://dxw1103.github.io/agent-self-evolving-loop/#compare)　·　[单文件版](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/SKILL.md)　·　[下载 ZIP](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop.zip)　·　[安装](#install)　·　[English](README_EN.md)**

[![MIT](https://img.shields.io/badge/license-MIT-08665e)](LICENSE) [![Release](https://img.shields.io/github/v/release/dxw1103/agent-self-evolving-loop?color=08665e)](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest) [![Markdown](https://img.shields.io/badge/storage-Markdown-08665e)](skills/agent-self-evolving-loop/assets)

# AI Agent 自我进化

**你每周都在帮 AI 改稿。上周那次修改，改变了它这周的写法吗？**

你说「先说结果」，下周又说「背景往后放」，第三周干脆把延期消息挪到了第一行。三份周报，三种说法，背后是同一个要求。

Agent 会把这三次纠正提炼成一条可以验证的规则，等你批准。

> **R1 · 结论先行**　写周报时，第一行交代最重要的结果，再解释原因。你指定其他模板时例外。

批准后，Agent 在同类任务里试用这条规则。收齐五次明确评分，你就能比较前后效果，决定保留还是回滚。每条规则的依据、版本和试跑记录都在你自己的四份 Markdown 文件里。

**[先做三轮盲选，看看你更喜欢哪种写法 →](https://dxw1103.github.io/agent-self-evolving-loop/#compare)** 同一件事，两种写法。选完再揭晓哪一版用了新规则。

## 15 秒看一次进化

[![模拟周报示例。用户连续三次把结论提前，批准试跑后，Agent 主动把延期消息写在首行。](docs/trial.gif)](https://dxw1103.github.io/agent-self-evolving-loop/)

| 同一份周报 | 第一行怎么写 |
|---|---|
| 纠正前 | 本周团队完成了两轮测试，经过讨论…… |
| 批准「结论先行」后 | **上线推迟 2 天。** 支付流程还需一轮复测。 |

**[亲手给 Agent 打分 →](https://dxw1103.github.io/agent-self-evolving-loop/)** 试试连续选五次「重做」，看看它会建议什么。动图和网页均使用虚构数据，网页无需登录。

## 一条规则如何留下来

[![自我进化闭环。记录反馈，三次同类纠正后提案，经批准再试跑五次，复盘时由用户确认归档。](docs/loop.png)](docs/loop.png)

同一份稿改三遍只算一次。没反馈就跳过。试跑中可以叫停。规则连续 30 天没用到，复盘时会建议归档，历史记录仍保留。

## 这周，Agent 究竟学到了什么？

下面是一次**模拟周复盘**。最值得看的是有几份能直接用，以及哪些地方仍要你动手改。

> **写作助理 · 本周 5 份周报**<br>
> 直接采用 4 份，改后采用 1 份，重做 0 份。试跑前的 3 份都需要修改。<br>
> R1 结论先行 · 试跑 5/5，平均分从 1.0 升至 1.8，建议保留，等你确认。<br>
> 剩下的修改是补负责人。本周 1 次，累计 2/3，还差一份独立任务才提议新规则。<br>
> 本周没有需要归档的规则。

一次只改一个做法，才容易看清它有没有帮助。想验证自己的场景？[复制三条实操口令](examples/try-it.md)，从一份最近改过的稿子开始。

<a id="install"></a>
## 安装

**只想复制一份文件？** [下载独立版 SKILL.md](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/SKILL.md)，已内嵌四份模板、案例和体检指南。把全文交给能读写本地文件的助手即可。与 ZIP 任选一种。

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

## 记住四句话

1. **初始化自我进化** — 新建缺少的文件，保留已有记录。
2. **记一条教训** — 说清哪次交付、哪里改了、最终有没有采用。
3. **查看试跑规则** — 只读查进度，分清待批准、试跑中和暂停待决定。
4. **做本周规则复盘** — 用八行以内看清高频问题与离下一条提案还差几次。

从 v1.0 或七列日志升级时，只更新技能，沿用原来的私有数据目录，无需覆盖日志。

## 你的 Agent 可以从哪些纠正中学习？

以下是六个示例。每条规则都应限定任务范围，避免把某次偏好套到所有工作上。

| 场景 | 你经常改的地方 | Agent 可以提议的规则 |
|---|---|---|
| 内容创作 | 每次都删掉开头的套话 | 教程开头直接写读者遇到的具体问题 |
| 编程 | 每次都要追问测过什么 | 修复缺陷时列出已运行的测试和未验证项 |
| 项目管理 | 会议纪要总漏掉责任人 | 每项行动附负责人和期限，未知项标待确认 |
| 个人学习 | 看完定义还是不懂 | 每个新概念配一个日常例子 |
| 课程设计 | 课堂练习缺少验收标准 | 每个练习附一条可观察的完成标准 |
| 多 Agent 协作 | 换助手后总要重讲进度 | 交接时分开写已确认事实和待验证假设 |

<details>
<summary><b>查看评分、试跑与回滚示例</b></summary>

| 你说 | 助手做什么 |
|---|---|
| 用这个 Skill，按已批准规则写本周周报 | 先读同一目录的规则，记录实际触发 |
| 这份直接用 | 记 2 分。改后用 1 分，重做或弃用 0 分。没反馈就跳过 |
| 批准 R1 v1.0 试跑 | 固定原做法与基线，收集五份有反馈的同类任务 |
| 做本周规则复盘 | 最多八行，列出高频纠正、试跑、决定和满 30 天未触发的归档建议 |
| 只读体检 | 按十项检查证据，缺失项标未知 |

同一份稿改三遍只算一次。基线采用最近最多五份可比评分，包含原本就做对的任务。比如之前均分 1.0，试跑拿到 2、1、2、2、2，均分升至 1.8，建议保留。小样本仅供决策，这是[模拟案例](skills/agent-self-evolving-loop/references/example.md)。

**一次 0 分会怎样？** 说「这篇重做」会记录本次结果。说「这条规则让结论失真，停一下」会暂停。也可在批准时约定「遇 0 即停」。只有实际恢复旧做法且核实后，才记为已回滚。

</details>

## 常见问题

**换个对话，Agent 还记得吗？**

在新会话加载 Skill，指向原来的私有工作目录，并要求按已批准规则执行。只有能读取这份台账的助手才能沿用规则。

**要接入 Notion 或额外的 API 吗？**

只需要能读写 [四份 Markdown 文件](skills/agent-self-evolving-loop/assets) 的助手。Skill 不会训练模型、后台监听或自动创建定时任务。需要每周复盘时可直接用口令，或授权助手将它加入已有周报。

**会多消耗 Token 吗？**

读取日志和生成复盘会占用模型上下文。日常只查当前助理和场景相关的规则，定期归档低频项可以减少读取量。

**能让多个 Agent 一起进化吗？**

可以。各助理分别计数，指定一名写入者维护共享日志。验证过的规则经过你批准后，再交给其他助理单独试跑。[查看协作与只读体检指南](skills/agent-self-evolving-loop/references/review.md)

## 作者与相关项目

[dxw1103](https://github.com/dxw1103) · 如果你还希望把任务进度交给另一个助手，可以搭配 [Notion 多 Agent 共享大脑](https://github.com/dxw1103/notion-multi-agent-shared-brain) 使用。

## 一起来改进

如果它帮你少改了一次稿，欢迎点 **Star**。更想知道哪条规则被你回滚了，欢迎[分享脱敏案例](https://github.com/dxw1103/agent-self-evolving-loop/issues/new/choose)。遇到安装问题，请附工具名、系统和卡住的步骤。

灵感来自 [@0xRafy 的 GrokBot 八步指南](https://x.com/0xRafy/status/2133971218634035204)。这里用单个 Agent 和四份本地文件就能起步。三次提议、五次评分是本项目的默认约定。采用 [MIT](LICENSE) 许可。

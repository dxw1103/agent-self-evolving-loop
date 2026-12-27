# 用自己的 AI 助手开始

[回首页](../README.md) · [手机轻量版](https://dxw1103.github.io/agent-self-evolving-loop/start.html) · [下载区](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest)

## 先看你的工具有什么入口

同一个品牌的手机版、电脑版和企业版可能不同。下表是选择建议。已验证 Codex 安装流程和两种 ZIP 的内容结构，其他客户端未逐一实机验证。看到「安装成功」后，仍要核对能否接续文件。

| 工具或场景 | 操作 |
|---|---|
| 普通豆包、Muse App、Dots、小豆或其他聊天助手 | 打开[轻量版](https://dxw1103.github.io/agent-self-evolving-loop/start.html)，复制到聊天框发送。没有文件权限也能练习，自己保存摘要。 |
| WorkBuddy | 在技能页找「添加技能 → 上传技能」。可先试[文件夹版 ZIP](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop.zip)。如果提示根目录缺少 SKILL.md，换[直接上传包](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop-upload.zip)。[官方常见问题](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/FAQ) |
| 豆包工作 | 在电脑版的技能管理中查看是否有本地上传入口。如要求 ZIP 顶层有 SKILL.md，选[直接上传包](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop-upload.zip)。[企业发布](https://open.doubao.com/document/review-and-publish/internal-use/publish-skills)还有图标、版本和审批等要求，这个通用包未做企业上架认证。 |
| Codex、Claude Code | 解压[文件夹版](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop.zip)，把整个 agent-self-evolving-loop 文件夹放到对应技能目录（例如 ~/.codex/skills/ 或 ~/.claude/skills/），重新打开对话。 |
| Grok Bot、Muse Code、Cursor 或其他能访问工作目录的助手 | 能加载技能时按工具要求选择包。没有安装器时，可让助手先读[单文件说明](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/SKILL.md)，再指定可读写的私人文件夹。无法写文件就改用轻量版。 |

## 怎么确认能用？

1. 先说「用 agent-self-evolving-loop 做自我进化自检，只查看，不写文件」。第一次看到缺少文件是正常的。
2. 确认位置只有你或指定的协作者能访问，再说「初始化自我进化」。应该看到使用说明、反馈、规则、归档四份文件。
3. 用真实任务说「记一条教训」，记下助手返回的任务编号。换个对话重新加载技能，指定同一位置，说「接续纠错记录，只读告诉我上次的任务编号」。对得上才开始记下一条。

<a id="shared"></a>
## 两个助手如何接力？

![助手 A 负责写入，助手 B 只看，双方使用同一个私有文件夹](../docs/shared.png)

比如电脑上的助手 A 记录了会议纪要 M07，另一台电脑上的助手 B 先只读核对 M07。两台电脑都叫 agent-improvement 的文件夹，内容可能完全不同。这个技能不提供云同步。

**能访问同一位置**时，指定 A 汇总并写入，B 只读和提建议。不同助手的纠正分开统计。**不能共享文件**时，让 A 导出脱敏摘要，手动交给 B。要继续记录时把新反馈带回 A，避免重复。不要把密码、客户信息或私人日志贴进公开问题区。

## 卡在哪一步？

- 找不到 SKILL.md → 检查上传的是否为项目源码，换成发布页的专用包。
- 能看见规则但保存不了 → 核对工作目录写入权限，先用轻量版保留摘要。
- 上次记录不见了 → 先停下，不要覆盖。对照原目录、任务编号和上次规则版本。
- 已有旧版 → 只更新技能本身，别把空白模板复制到现有记录上。两个 ZIP 二选一。

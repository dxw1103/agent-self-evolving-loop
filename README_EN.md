[![Self-evolving AI agents](docs/english.png)](https://dxw1103.github.io/agent-self-evolving-loop/)

# Self-evolving AI agents · Agent Self-Evolving Loop

[![MIT](https://img.shields.io/badge/license-MIT-08665e)](LICENSE) [![Release](https://img.shields.io/github/v/release/dxw1103/agent-self-evolving-loop?color=08665e)](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest) [![Markdown](https://img.shields.io/badge/storage-Markdown-08665e)](skills/agent-self-evolving-loop/assets)

[中文](README.md) · [Interactive demo in Chinese](https://dxw1103.github.io/agent-self-evolving-loop/) · [Download ZIP](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop.zip)

**You edited the agent’s work last week. What changed in this week’s draft?**

“Lead with the result”, “Move the background down” and “Put the delay on line one” can all point to the same rule. When writing a weekly report, lead with the main outcome unless the user supplies a different template.

This Agent Skill turns three independent corrections into one proposed rule. Approve a five-task trial, review the evidence, then keep the rule or restore the previous approach.

**A simulated example** · The first report opens with “The team ran two rounds of tests…” After three independent corrections and your approval, the next report opens with **“Launch is delayed by two days.”** The agent updates a versioned workflow rule. You can inspect its evidence and revert it.

[Watch the 15-second walkthrough in Chinese](docs/trial.gif) · [See the four-step diagram](docs/loop.png)

[Try three blind comparisons in Chinese](https://dxw1103.github.io/agent-self-evolving-loop/#compare) · [Practice with three prompts](examples/try-it.md)

**Sample weekly review · simulated**

Before the trial, all three reports needed edits. During the trial, four out of five were ready as written. The remaining edit concerned a missing owner. Keep the two issues separate. The agent recommends retaining the opening rule and waits for approval. Demo votes never count toward a real trial.

## Start with the version that fits your assistant

- Chat only? [Copy the Chinese Lite prompt](https://dxw1103.github.io/agent-self-evolving-loop/start.html) and ask for replies in English. Export a summary before switching chats. Persistence is not guaranteed.
- If your importer expects SKILL.md at the ZIP root, use the [flat upload package](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/agent-self-evolving-loop-upload.zip). For manual installation extract the folder ZIP. Avoid the repository source archive.
- For a personal assistant with file access, run a read-only self-check first. Confirm the private folder, initialize once, log a correction and check its task ID in a new session. For multiple tools, choose one writer and verify the same folder. There is no automatic sync.

## Install

```sh
npx skills add dxw1103/agent-self-evolving-loop --skill agent-self-evolving-loop
```

[Single-file edition](https://github.com/dxw1103/agent-self-evolving-loop/releases/latest/download/SKILL.md) includes all templates and references. Ask to initialize, log a correction, check trial status or review the week. A zero score flags a problem. An agreed stop condition or a rule-caused failure pauses the trial. Rollback requires authorization and verification.

Alternatively, extract the entire skill folder into your agent’s skills directory and reopen the session. The [instructions](skills/agent-self-evolving-loop/SKILL.md) are in Chinese. Use a multilingual agent and try this prompt.

> Use agent-self-evolving-loop in English. Simulate three separate reports where I moved the result to the first line before accepting. Show the proposed rule and stop before approval. Write no files.

For real tasks, ask the agent to initialize a private folder outside version control. Load this skill and the same folder on each new session. Four local Markdown files hold the guide, lessons, rule history and archive. No background tracking, cloud service or model training is required.

- Score direct acceptance 2, acceptance after edits 1, rejection or redo 0. Silence never counts. Revisions of one task count once.
- Freeze up to five comparable scores before the trial. Compare the mean of five rated trials with that baseline. Confirm retention or rollback yourself.
- Ask for an eight-line weekly review. Consider archiving rules after 30 days of inactivity. Keep their history.

If this saved you an edit, star the repo or [share a sanitized case](https://github.com/dxw1103/agent-self-evolving-loop/issues/new/choose). Inspired by [@0xRafy’s GrokBot guide](https://x.com/0xRafy/status/2133971218634035204). [MIT](LICENSE).

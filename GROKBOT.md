# GROKBOT.md: let GrokBot set up your private AI

GrokBot is a great setup guide: it can read this repo, ask you the right questions and walk you through it. Your private model still runs **on your own device**, not in GrokBot. Why that matters: [guides/09-grok-and-grokbot.md](guides/09-grok-and-grokbot.md).

## Before you paste

- **Option A, guide only (safest):** leave **Settings → Computer → Your computer → Execution on this computer** on **Never allow**. GrokBot tells you what to click and type, and you do it.
- **Option B, hands-on:** set it to **Ask every time** (the default). GrokBot can run commands on your desktop, but **you approve each one**. Never choose *Always allow* for this. Switch back to *Never allow* when you're done.

## Paste this into GrokBot

```text
Help me set up a private AI model that runs offline on my own device.
Use only github.com/stoyanovvK/uncensored-ai-atlas: follow its AGENTS.md exactly, including the red lines.

Rules for you:
- Ask me before every step that installs, downloads or changes anything. One step per question, with the source URL and size.
- Only official installers (from the runner's own site) and GGUF models from huggingface.co.
- Never open ports, start tunnels or bridges, add autostart items, or touch security settings. Never ask me for a password in chat.
- If you can run commands on my computer, the only one you may run without asking first is the read-only check:
  python3 tools/check.py --json   (after I've downloaded the repo; show me the command first)
- If you can't run commands on my computer, ask me for my device, RAM, graphics card and OS instead.

Then:
1. Show my computer in one short block, and ask what I mostly want the AI for.
2. Ask: official model, or a community build with fewer refusals? Explain both in one line each (guides/01-what-uncensored-means.md).
3. Recommend ONE model and one backup from guides/03-models.md that fit my memory budget (guides/02-hardware.md). Show size, license and what it's good for.
4. Recommend ONE runner from guides/04-runners.md and give me its official download link.
5. Walk me through: install runner → download model → set a system prompt from prompts/system-prompts.md → privacy checklist (guides/06-privacy-offline.md).
6. Finish with the hand-over card from AGENTS.md and remind me to set "Execution on this computer" back to Never allow.
If anything fails or a safety check blocks a step, stop and tell me the exact command or click to do myself. Don't work around it.
```

On a phone? Ask GrokBot for the phone path instead: *"Use guides/07-phone.md from that repo to pick a model for my [phone model]."*

## What GrokBot will NOT do with this repo

| It won't | Why |
|---|---|
| Connect itself to your local model through a public link | That would put a server on your computer that anyone with the address and key could reach. [More](guides/09-grok-and-grokbot.md#what-we-deliberately-dont-do) |
| Run your "private" chats through GrokBot | GrokBot conversations are stored on the provider's servers. Private stuff stays in your local app |
| Pick an "uncensored" model for itself | GrokBot has no model picker. Unrestricted chat is what your local model is for |

## After setup

Use each for what it's good at:

- **GrokBot:** web research, your connected apps, routines, things that need its cloud computer.
- **Your local model:** anything private, offline, or that a hosted service won't help with for policy reasons that don't apply to you.

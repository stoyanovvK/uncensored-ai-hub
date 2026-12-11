# 09 · Grok & GrokBot: where they fit

Grok and GrokBot come up in every "uncensored AI" thread, so here's the honest picture, from the official docs at [docs.grok.com](https://docs.grok.com) (checked 2026-12-11).

## Grok (the chat app)

A hosted assistant from xAI (the docs now also use the name SpaceXSI). Its data rules are in [08 · Hosted policies](08-hosted-policies.md#at-a-glance): "Improve the model" is on by default and you can turn it off. **Private Chat** is never used for training and is deleted within 30 days ([grok.com/safety](https://grok.com/safety)). Its Acceptable Use Policy page wouldn't load for us, so we don't summarize it here: read it yourself at [x.ai/legal/acceptable-use-policy](https://x.ai/legal/acceptable-use-policy).

On the API, the `guidelines` moderation setting can only make Grok **stricter**, not looser.

## GrokBot (the agent)

GrokBot is an agent that works on **its own cloud computer**: a browser, a command line and files, shared by all your Bots ([docs](https://docs.grok.com/grok-bot/computer-and-apps)). Things to know before you mix it with local AI:

| Fact (from the official docs) | What it means for you |
|---|---|
| Conversations and memory are stored on the provider's servers ([data & privacy](https://docs.grok.com/grok-bot/security/data-and-privacy)) | Anything you send through GrokBot is **not** local, even if a local model wrote the answer |
| With **Privacy Mode** on, GrokBot data isn't used for training | Turn it on if you care |
| There's **no model picker**: GrokBot chooses a first-party or third-party model per task ([FAQ](https://docs.grok.com/grok-bot/faq)) | You can't pick an "uncensored" model inside GrokBot |
| Your own Mac/PC is separate. A Bot runs commands there only if **Execution on this computer** allows it: *Ask every time* (default), *Always allow* or *Never allow* ([approvals](https://docs.grok.com/grok-bot/approvals-security-and-privacy#control-access-to-your-local-computer)) | The docs themselves recommend **Never allow** unless a Bot has a specific reason. Keep *Ask every time* while setting up, then switch back |
| Local MCP servers run on the Bot's **cloud** computer, not yours ([MCP](https://docs.grok.com/grok-bot/mcp)) | GrokBot can't reach a model on your `localhost` unless you put it on the internet |

## Three safe ways to use them together

**1. GrokBot as your setup guide (recommended).** Send it [GROKBOT.md](../GROKBOT.md). It asks about your machine, picks a model from this repo's tables, and walks you through the official installers step by step. If you allow *Ask every time*, it can run read-only checks and official installers on your desktop, and **you approve every single command**. Switch back to *Never allow* when you're done.

**2. Split the work.** Use GrokBot for things that need the web, your apps and its cloud computer. Use your local model for anything private: journals, health, legal drafts, fiction you don't want on anyone's server. Copy-paste between them by hand when you choose to.

**3. One-off local answers, with approval.** With *Ask every time* on, you can ask GrokBot to run `ollama run my-ai "..."` on your desktop. You approve the command, your model answers, GrokBot reads the result. That saves GrokBot's usage, **but the question and answer now pass through GrokBot's servers**. Fine for convenience, wrong for secrets.

## What we deliberately don't do

Some repos connect GrokBot to your local model with a **public tunnel** (e.g. a Cloudflare quick tunnel), a bridge server that **starts at login**, and processes detached so an agent's shell can't stop them. It works, but it means:

- your computer runs a server reachable from the internet, protected only by a key;
- it keeps running after you forget about it;
- the tunnel binary is often downloaded without a checksum check;
- your "private" model's input and output still go through GrokBot's servers anyway.

That's a lot of risk for little privacy gain, so this repo has **no tunnels, no bridges and no autostart**. If you really need remote access to your own model, use a private network you control (e.g. your own VPN), not a public link, and understand what you're opening.

Back to the [README](../README.md)

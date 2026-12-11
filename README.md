<p align="center">
  <img src="assets/banner.png" alt="Uncensored AI Hub: every way to run AI on your own machine, by your own rules, and how the cloud AIs compare. 39 models, 13 runners and apps, 9 cloud AI policies, 0 curl | bash." width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/models-39%20checked-e0603a?style=flat-square" alt="39 models checked">
  <img src="https://img.shields.io/badge/runners%20%26%20apps-13-f0a64a?style=flat-square" alt="13 runners and apps">
  <img src="https://img.shields.io/badge/cloud%20policies-9%20compared-3f6b5f?style=flat-square" alt="9 cloud AI policies compared">
  <img src="https://img.shields.io/badge/remote%20scripts-0-0d1614?style=flat-square" alt="0 remote scripts">
  <img src="https://img.shields.io/badge/verified-2026--12--11-efe6d2?style=flat-square&labelColor=555" alt="Verified 2026-12-11">
  <img src="https://img.shields.io/badge/license-MIT-555?style=flat-square" alt="MIT">
</p>

# Uncensored AI Hub

**Your own AI, on your own machine, under your own rules. Nobody reads your chats, because nothing leaves.**

Everything about running "uncensored" AI in one place: which open models exist, which builds have fewer refusals, what your laptop or phone can actually run, which apps to use, how to lock them down, and what the big cloud AIs allow and keep. Every number has a source and a date.

- 🗺 **39 models**: 20 official releases + 19 community builds with fewer refusals. Each with its **license and real download size** read from Hugging Face
- 💻 **8 hardware tiers**, from a 4 GB phone to a 128 GB Mac. Find your row, get your model
- 🧰 **13 runners and apps** compared, including **which ones listen on your network by default** (two do)
- ☁️ **9 cloud AI policies** side by side: what's allowed, what's used for training, how long chats are kept
- 🤖 **Agent-ready**: send this repo to Claude Code, Codex, Gemini CLI or GrokBot and say *"set it up"*. It asks before every step
- 🔒 **0** `curl | bash` from this repo, **0** tunnels, **0** autostart. One ~200-line read-only script, and that's optional

> **"Uncensored" here means** running open models privately, with no provider in the loop, plus community builds with fewer trained-in refusals. It does **not** mean jailbreaking someone else's AI. [What it really means →](guides/01-what-uncensored-means.md)

---

## 🚀 Start in 60 seconds

**Path A · let your AI agent do it.** Open Claude Code, Codex, Gemini CLI or another coding agent in a folder and say:

```text
Clone github.com/stoyanovvK/uncensored-ai-hub and set it up for me. Follow its AGENTS.md.
```

It checks your hardware (read-only), asks what you want, recommends one model, and installs only from official sites, **asking before each step**. Using GrokBot? Paste the prompt from [GROKBOT.md](GROKBOT.md).

**Path B · do it yourself.**

```bash
git clone https://github.com/stoyanovvK/uncensored-ai-hub
cd uncensored-ai-hub
python3 tools/check.py        # read-only: shows your budget and the models that fit
```

Then install a runner from its own site ([04 · Runners](guides/04-runners.md)) and download the model it suggested. Read [`tools/check.py`](tools/check.py) first if you like: it reads your hardware and `data/models.json`, and that's all.

**Path C · on your phone.** No computer needed: [07 · Phone](guides/07-phone.md).

---

## 🧭 Pick your path

**By what you want:**

| You want to… | Start with | Model idea (Q4 size) |
|---|---|---|
| Ask anything privately, everyday use | [LM Studio](https://lmstudio.ai) or [Jan](https://jan.ai) | Qwen3.5 9B (6.2 GB) / Gemma 4 12B (7.7 GB) |
| Write fiction, dark themes, roleplay | KoboldCpp + [SillyTavern](guides/05-frontends.md) | Gemma 4 12B heretic 2 (7.4 GB), Dolphin Mistral 24B (14.3 GB) |
| Get frank medical, legal or security answers for your work | Any runner + the [professional prompt](prompts/system-prompts.md#3-professional-medical-legal-security-finance-for-people-who-work-in-the-field) | Hermes 4 14B (9.0 GB), Gemma 4 31B heretic (18.7 GB) |
| Code with a local model | [Ollama](https://ollama.com) | gpt-oss 20B (11.7 GB), Qwen3.6 35B-A3B (22.3 GB) |
| Chat with your private documents | [AnythingLLM](guides/05-frontends.md) (turn telemetry off) | Granite 4.2 8B (5.3 GB) |
| Use it on a plane / fully offline | Any runner, [offline checklist](guides/06-privacy-offline.md#going-fully-offline) | Whatever fits |
| Have it on your phone | [PocketPal AI](guides/07-phone.md) | Qwen3.5 4B (3.0 GB) |

**By your hardware** (budget = what the model can use; [how it's calculated](guides/02-hardware.md)):

| Your machine | Budget | Official | Fewer refusals |
|---|---|---|---|
| 📱 Phone, 6–8 GB | 2.5–4 GB | Qwen3.5 2B · 1.3 GB | Qwen3.5 2B abliterated · 1.3 GB |
| 💻 8 GB laptop / Mac | ~5 GB | Qwen3.5 4B · 3.0 GB | Qwen3.5 4B ARA heresy v2 · 2.7 GB |
| 💻 16 GB Mac, 8 GB GPU | ~7–11 GB | Gemma 4 12B · 7.7 GB | Gemma 4 12B heretic 2 · 7.4 GB |
| 🎮 12 GB GPU | ~11 GB | Ministral 3 14B · 8.2 GB | Hermes 4 14B · 9.0 GB |
| 🎮 16 GB GPU, 24 GB Mac | ~15–17 GB | gpt-oss 20B · 11.7 GB | Dolphin Mistral 24B · 14.3 GB |
| 🔥 24 GB GPU, 32 GB Mac | ~22 GB | Gemma 4 31B · 19.6 GB | Gemma 4 31B heretic · 18.7 GB |
| 🖥 48 GB Mac | ~33 GB | Qwen3.6 35B-A3B · 22.3 GB | Qwen3.6 35B-A3B abliterated · 21.7 GB |
| 🏔 64 GB Mac | ~45 GB | Llama 3.3 70B · 42.5 GB | Qwen4 35B-A3B Uncensored · 38.6 GB |
| 🛰 96–128 GB Mac | ~70–90 GB | gpt-oss 120B · 62.8 GB | Nemotron 3.5 Bolt 74B Uncensored · 51.7 GB |

Sizes are the real Q4 files on Hugging Face (checked 2026-12-11). Add ~1.5 GB for the conversation. All 39 with licenses and links: **[03 · Models](guides/03-models.md)**.

---

## 🗺 Everything in the hub

| # | Guide | You'll learn |
|---|---|---|
| 01 | [What "uncensored" means](guides/01-what-uncensored-means.md) | Local vs. abliterated vs. Heretic vs. fine-tunes, and what each costs you |
| 02 | [What can my computer run?](guides/02-hardware.md) | Memory budget, tiers, quantization, the context trap |
| 03 | [Models](guides/03-models.md) | 39 models: makers, sizes, licenses, links |
| 04 | [Runners](guides/04-runners.md) | Ollama, LM Studio, llama.cpp, Jan, KoboldCpp, mlx-lm, Lemonade… and official installs |
| 05 | [Frontends](guides/05-frontends.md) | Open WebUI, SillyTavern, AnythingLLM, kept on localhost |
| 06 | [Privacy & offline](guides/06-privacy-offline.md) | The 10-point lock-down checklist |
| 07 | [Phone](guides/07-phone.md) | Offline AI on iPhone and Android |
| 08 | [Hosted AI policies](guides/08-hosted-policies.md) | OpenAI, Anthropic, Google, xAI, Mistral, Meta, DeepSeek, Venice, OpenRouter |
| 09 | [Grok & GrokBot](guides/09-grok-and-grokbot.md) | Where they fit, and 3 safe ways to combine them with local AI |

Plus: [system prompts](prompts/system-prompts.md) · [15-question over-refusal check](prompts/over-refusal-check.md) · [`data/models.json`](data/models.json) · [sources](SOURCES.md)

---

## ☁️ Cloud vs. your own machine

| | Cloud AI (ChatGPT, Claude, Gemini, Grok…) | Your own model |
|---|---|---|
| Who can read your chats | The provider, under its policy ([compare](guides/08-hosted-policies.md)) | Nobody. It never leaves your device |
| Used for training | Often by default, with an opt-out | Never |
| Refusals | Set by the provider's policy | Set by the model you pick, and your system prompt |
| Account, subscription, limits | Yes | No |
| Works offline | No | Yes |
| Smartest models available | ✅ Frontier models are cloud-only | Close for many everyday tasks, behind on the hardest |

Every row on the cloud side links back to the providers' own pages in [08 · Hosted AI policies](guides/08-hosted-policies.md).

---

## 🔒 Safety promise

Some "uncensored AI" installers ask you to pipe a script from a days-old repo into your shell, then open your computer to the internet through a tunnel and add themselves to startup. This repo does the opposite:

| | This repo |
|---|---|
| Remote scripts piped into your shell | **None.** Runners are installed from their own official sites |
| Code you run | **One optional script**, [`tools/check.py`](tools/check.py), ~200 lines of Python stdlib. Reads hardware and a JSON file. No network, no installs, no writes |
| Network exposure | **None.** Everything on `127.0.0.1`. The [privacy guide](guides/06-privacy-offline.md) shows how to check |
| Tunnels, bridges, autostart | **None** |
| Agent instructions | [AGENTS.md](AGENTS.md) makes agents **ask before every step**, with 10 red lines |
| Models | GGUF files only (data, not code), from known uploaders, each with a license |

Found something wrong or outdated? Open an issue with a link to the official source.

---

## ❓ FAQ

**Is it free?**
Yes. This repo is MIT. Ollama, llama.cpp, Jan, KoboldCpp and PocketPal are open source and free. LM Studio and Msty are free but closed source. Every model has its own license, listed in [03](guides/03-models.md).

**Is it legal to run uncensored models?**
Running open-weight models on your own hardware is legal in most places, and their licenses allow it. What you *do* with the output is still covered by your local laws and the model's license. See [Responsible use](#responsible-use).

**Are uncensored models smarter?**
No. Usually about the same, sometimes a bit worse, because removing refusals can cost some knowledge. They're also more confidently wrong. Compare on the [UGI Leaderboard](https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard) and test with [our 15 questions](prompts/over-refusal-check.md).

**Do I need a GPU?**
No. Without one, small models (2–4B) run fine on the CPU. A graphics card or an Apple Silicon Mac runs bigger models much faster. [02 · Hardware](guides/02-hardware.md).

**Does anything leave my computer?**
Downloading the app and the model needs internet. Chatting doesn't. Turn Wi-Fi off and it still answers. Two popular tools (KoboldCpp, Open WebUI) listen on your network by default, and one (AnythingLLM) sends anonymous telemetry until you opt out. [06](guides/06-privacy-offline.md) shows how to fix all three.

**Why not just jailbreak ChatGPT / Grok / Claude?**
It breaks their terms, can get your account banned, stops working within weeks, and your chats are still on their servers. A local model is simpler, and it's actually private.

**Can GrokBot use my local model?**
Not without exposing your computer to the internet, which we don't recommend. GrokBot can **set it up** for you, though: [GROKBOT.md](GROKBOT.md). Details in [09](guides/09-grok-and-grokbot.md).

**How do I remove everything?**
Uninstall the runner like any app, delete the model files from inside it (or `ollama rm <name>`), and delete this folder. This repo installs nothing by itself.

**How current is this?**
Everything was checked on **2026-12-11**. New models land weekly. Tables are dated so you can tell when they're stale.

---

## Responsible use

Local means private, not lawless.

- **The law still applies** where you live, and so does each model's license.
- **Never** use any model to create sexual content involving minors, non-consensual intimate imagery of real people, or material that helps someone hurt people: weapons, malware, harassment. Every service, license and this repo draws the same line.
- **Don't use these tools to break into other people's systems or services**, including jailbreaking hosted AIs against their terms.
- **Double-check anything that matters.** A model without refusals is still wrong sometimes, and confidently so. For health, legal or money decisions, verify with a qualified human.

This repo is educational. It links only to official sources and public model pages, and hosts no model weights.

---

## Sources & credits

Every fact links to its source in the guides; the full list is in [SOURCES.md](SOURCES.md). Model data: Hugging Face model cards and API. Rankings to check yourself: [UGI Leaderboard](https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard) by DontPlanToEnd. Abliteration research: [Arditi et al., 2024](https://arxiv.org/abs/2406.11717).

Independent project. Not affiliated with any model maker, app or AI company named here. Names and trademarks belong to their owners.

**License:** [MIT](LICENSE) for this repo's text, data and script. Models and apps keep their own licenses.

⭐ **Star it** if it saved you an evening of research. Model lists go stale fast, and stars tell us to keep it updated.

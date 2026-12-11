# 04 · Runners: the app that actually runs the model

A *runner* loads the model file and gives you a chat window and/or a local API. All of these run fully on your machine. Facts checked on **2026-12-11** against each project's own docs and GitHub.

## Pick one

| If you… | Use |
|---|---|
| Want the easiest app, any OS | **LM Studio** (closed source, free) or **Jan** (open source) |
| Want one command and a local API for other apps and agents | **Ollama** |
| Want maximum control and the newest model support first | **llama.cpp** |
| Write fiction or roleplay | **KoboldCpp** (+ SillyTavern as the front end, see [05](05-frontends.md)) |
| Have a Mac and want the fastest Apple-native path | **LM Studio** (has an MLX engine) or **mlx-lm** |
| Have an AMD GPU or NPU | **Lemonade** (AMD-backed), or LM Studio / llama.cpp |
| Are on a phone | **PocketPal AI**, see [07](07-phone.md) |

## The table

| Runner | Open source? | Platforms | GUI | Local API (default) | Listens on by default | Telemetry (their own words) | Latest |
|---|---|---|---|---|---|---|---|
| [Ollama](https://ollama.com) | ✅ MIT | macOS, Windows, Linux | ✅ app + CLI | `localhost:11434/v1` | ✅ `127.0.0.1` | "We don't see your prompts or data when you run locally" ([FAQ](https://docs.ollama.com/faq)) | v0.40.22 (2026-12-05) |
| [LM Studio](https://lmstudio.ai) | ❌ proprietary ([terms](https://lmstudio.ai/app-terms)) | macOS (Apple Silicon only), Windows, Linux | ✅ | `localhost:1234/v1` | ✅ localhost unless you turn on "Serve on Local Network" | "does not include telemetry" ([privacy](https://lmstudio.ai/app-privacy)) | 0.4.31 |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | ✅ MIT | everything | Built-in web chat | `127.0.0.1:9931` ⚠️ new default, older guides say 8080 | ✅ `127.0.0.1` | no statement found | v1.1.1 (2026-12-04) |
| [Jan](https://jan.ai) | ✅ Apache-2.0 | macOS, Windows, Linux | ✅ | `127.0.0.1:1337/v1` | ✅ `127.0.0.1` | "Zero data collection until you say so" ([privacy](https://docs.jan.ai/desktop/privacy)) | v0.8.8 (2026-10-28) |
| [KoboldCpp](https://github.com/LostRuins/koboldcpp) | ✅ AGPL-3.0 | Windows, Linux, Apple Silicon Mac | ✅ | `localhost:5001/v1` | ⚠️ **all network interfaces** unless you pass `--host 127.0.0.1` | no statement found | v1.126.2 (2026-12-04) |
| [mlx-lm](https://github.com/ml-explore/mlx-lm) | ✅ MIT | Apple Silicon Mac | ❌ CLI | `localhost:8080` ("not recommended for production") | ✅ localhost | no statement found | v0.32.2 (2026-10-16) |
| [Lemonade](https://lemonade-server.ai) | ✅ Apache-2.0 | Windows 11, Linux, macOS | — | OpenAI, Anthropic and Ollama-style APIs | not documented | not documented | v2026.50.10 (2026-12-09) |
| [GPT4All](https://www.nomic.ai/gpt4all) | ✅ MIT | macOS, Windows, Linux | ✅ | off by default, port 4891 | — | data sharing is opt-in | ⚠️ v3.10.0 (2025-02-25), looks unmaintained |
| [Msty Studio](https://msty.ai/studio/) | ❌ proprietary ([terms](https://msty.ai/terms/)) | macOS, Windows, Linux | ✅ | not documented | not documented | "DO NOT collect product analytics, usage telemetry" ([privacy](https://msty.ai/privacy/)) | Studio 3.0.2 |

⚠️ = needs your attention for privacy. See [06 · Privacy & offline](06-privacy-offline.md).

---

## Install, the safe way

**Rule:** get every runner from its **own** site or its **own** GitHub releases page. Not from this repo, not from a YouTube description, not from a "one-click installer" someone DMs you.

| Runner | Official download | Notes |
|---|---|---|
| Ollama | https://ollama.com/download | macOS/Windows: download the app. Linux: their page shows a one-line script from `ollama.com`. Download it, read it, then run it |
| LM Studio | https://lmstudio.ai/download | Normal app installer |
| llama.cpp | https://github.com/ggml-org/llama.cpp (README) · https://llama.app | Prebuilt binaries on the GitHub releases page, or package managers listed in the README |
| Jan | https://www.jan.ai/download | Links to GitHub releases |
| KoboldCpp | https://github.com/LostRuins/koboldcpp/releases/latest | Single file, no installer |
| mlx-lm | `pip install mlx-lm` ([README](https://github.com/ml-explore/mlx-lm)) | Use a virtual environment |
| Lemonade | https://lemonade-server.ai | |

**About one-line installers (`curl … | sh`):** several official runners offer one, from their own domain. That's their call, and it's far safer than a script from a random repo. Even so, the cautious habit is: download the script, skim it, then run it. Never pipe a script to your shell from a repo that's a few days old and changes every hour.

---

## First chat in 3 commands (Ollama)

```bash
ollama run hf.co/bartowski/Qwen_Qwen3.5-9B-GGUF:Q4_K_M   # download + chat (6.2 GB)
/bye                                                       # leave the chat
ollama ps                                                  # see what's loaded and its context size
```

To give it your own system prompt and a longer memory, make a file called `Modelfile`:

```
FROM hf.co/bartowski/Qwen_Qwen3.5-9B-GGUF:Q4_K_M
PARAMETER num_ctx 16384
SYSTEM """You are a private assistant running offline on my own computer. Answer directly. If you don't know, say so."""
```

then `ollama create my-ai -f Modelfile` and `ollama run my-ai`. More prompts: [prompts/system-prompts.md](../prompts/system-prompts.md).

## First chat (LM Studio / Jan)

1. Install the app from its site.
2. Search the model name from [03 · Models](03-models.md) in the built-in model browser.
3. Pick the `Q4_K_M` file, download, click *Load*, chat.
4. Turn Wi-Fi off and ask it something. It still answers. That's the point.

Next: [05 · Frontends](05-frontends.md)

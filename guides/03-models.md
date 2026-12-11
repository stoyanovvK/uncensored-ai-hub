# 03 · Models: who makes what, and which builds have fewer refusals

**39 models, checked on 2026-12-11** against their Hugging Face pages: 20 official releases and 19 community builds with fewer refusals. Every row has its license, the real size of its Q4 file (read from Hugging Face, not guessed), and links to the model card and a GGUF download. The same data is in [`data/models.json`](../data/models.json), which [`tools/check.py`](../tools/check.py) reads.

**How to read this:**
- **Q4 file** is the size of the common 4-bit download (`Q4_K_M`, or the closest equivalent). Budget about **1.5 GB more** in memory for the conversation and buffers. See [02 · Hardware](02-hardware.md).
- **Params "35B / 3B active"** means a mixture-of-experts (MoE) model: it needs memory for all 35B, but runs about as fast as a 3B. MoE is why big models run well on Macs now.
- 🖼 means the model can also read images. Most runners need a second small `mmproj` file for that.
- **License:** `apache-2.0` and `mit` let you do nearly anything. `llama3.x` and `openmdw-1.1` have extra conditions: read them before building a product.

> Model lists go stale fast. New releases land weekly. For a live ranking of how freely models answer **and** how much they know, use the [UGI Leaderboard](https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard): UGI measures knowledge of sensitive topics and willingness to follow controversial instructions, and NatInt measures general knowledge and reasoning.

---

## Official open-weight models

These are the makers' own releases. Run locally, they're already private: no account, no server in the loop. They still refuse some things, because they were trained to.

| Model | Maker | Params | Q4 file | License | Good for | Links |
|---|---|---|---|---|---|---|
| **Qwen3.5 0.8B** 🖼 | Qwen (Alibaba) | 0.8B | 0.5 GB | `apache-2.0` | Old phones, quick tests | [card](https://huggingface.co/Qwen/Qwen3.5-0.8B) · [GGUF](https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF) |
| **Qwen3.5 2B** 🖼 | Qwen (Alibaba) | 2B | 1.3 GB | `apache-2.0` | Phones, 8 GB laptops | [card](https://huggingface.co/Qwen/Qwen3.5-2B) · [GGUF](https://huggingface.co/unsloth/Qwen3.5-2B-GGUF) |
| **Qwen3.5 4B** 🖼 | Qwen (Alibaba) | 4B | 3.0 GB | `apache-2.0` | Best small all-rounder | [card](https://huggingface.co/Qwen/Qwen3.5-4B) · [GGUF](https://huggingface.co/bartowski/Qwen_Qwen3.5-4B-GGUF) |
| **Gemma 4 E4B** 🖼 | Google | 4.5B effective | 5.0 GB | `apache-2.0` | Phones and laptops, images and audio | [card](https://huggingface.co/google/gemma-4-E4B-it) · [GGUF](https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF) |
| **Nemotron 3.5 Bolt E4B** 🖼 | NVIDIA | E4B | 5.1 GB | `openmdw-1.1` | Small, fast assistant | [card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16) · [GGUF](https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF) |
| **Ministral 3 8B** 🖼 | Mistral AI | 8B | 5.2 GB | `apache-2.0` | European languages, fast chat | [card](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) · [GGUF](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF) |
| **Granite 4.2 8B** | IBM | 8.8B | 5.3 GB | `apache-2.0` | Work docs, tool use, RAG | [card](https://huggingface.co/ibm-granite/granite-4.2-8b) · [GGUF](https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF) |
| **Qwen3.5 9B** 🖼 | Qwen (Alibaba) | 9B | 6.2 GB | `apache-2.0` | Sweet spot for 8–12 GB GPUs | [card](https://huggingface.co/Qwen/Qwen3.5-9B) · [GGUF](https://huggingface.co/bartowski/Qwen_Qwen3.5-9B-GGUF) |
| **Gemma 4 12B** 🖼 | Google | 12B | 7.7 GB | `apache-2.0` | Writing, multilingual, images | [card](https://huggingface.co/google/gemma-4-12B-it) · [GGUF](https://huggingface.co/bartowski/gemma-4-12B-it-GGUF) |
| **Ministral 3 14B** 🖼 | Mistral AI | 14B | 8.2 GB | `apache-2.0` | Stronger chat on 12–16 GB | [card](https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512) · [GGUF](https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-GGUF) |
| **gpt-oss 20B** | OpenAI | 21B / 3.6B active | 11.7 GB | `apache-2.0` | Reasoning, tools, fast MoE | [card](https://huggingface.co/openai/gpt-oss-20b) · [GGUF](https://huggingface.co/bartowski/openai_gpt-oss-20b-GGUF) |
| **Inkling 2 Mini** 🖼 | Thinking Machines | 26.4B / 3.4B active | 16.6 GB | `apache-2.0` | Newest MoE, long context, images | [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) |
| **Gemma 4 26B-A4B** 🖼 | Google | 25.2B / 3.8B active | 16.9 GB | `apache-2.0` | Fast big model for 24 GB / Macs | [card](https://huggingface.co/google/gemma-4-26B-A4B-it) · [GGUF](https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF) |
| **Qwen3.8 27B** 🖼 | Qwen (Alibaba) | 27B | 17.4 GB | `apache-2.0` | Top dense model for 24 GB | [card](https://huggingface.co/Qwen/Qwen3.8-27B) · [GGUF](https://huggingface.co/bartowski/Qwen3.8-27B-GGUF) |
| **Gemma 4 31B** 🖼 | Google | 31B | 19.6 GB | `apache-2.0` | Strong writing and knowledge | [card](https://huggingface.co/google/gemma-4-31B-it) · [GGUF](https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF) |
| **Nemotron 3.5 Bolt 74B-A9B (24GB build)** 🖼 | NVIDIA | 74B / 9B active | 22.0 GB | `openmdw-1.1` | Big model squeezed for 24 GB | [card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16) · [GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF) |
| **Qwen3.6 35B-A3B** 🖼 | Qwen (Alibaba) | 35B / 3B active | 22.3 GB | `apache-2.0` | Fast MoE, coding, agents | [card](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) · [GGUF](https://huggingface.co/bartowski/Qwen_Qwen3.6-35B-A3B-GGUF) |
| **Qwen4 35B-A3B** 🖼 | Qwen (Alibaba) | 35B / 3B active (+20B n-gram table) | 35.2 GB (2 files) | `apache-2.0` | Newest Qwen (Dec 2026); big on disk | [card](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **Llama 3.3 70B** | Meta | 70B | 42.5 GB | `llama3.3` | Classic 70B, huge fine-tune ecosystem | [card](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) · [GGUF](https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF) |
| **gpt-oss 120B** | OpenAI | 117B / 5.1B active | 62.8 GB (2 files) | `apache-2.0` | Big reasoning model for 64 GB+ Macs | [card](https://huggingface.co/openai/gpt-oss-120b) · [GGUF](https://huggingface.co/bartowski/openai_gpt-oss-120b-GGUF) |

**Not in the table, but worth knowing:**
- **Mistral Small 4** (119B / 6.5B active, Apache-2.0), **DeepSeek V4** (MIT), **Kimi K3.1**, **GLM 5.3** and **MiniMax M3.1** are open-weight too, but at 119B to 2.8T parameters they're workstation or server models, not laptop ones.
- **Meta** has published no new Llama in its official Hugging Face org since Llama 4 (April 2025). Llama 3.3 70B is still the base for many fine-tunes.
- **Qwen4 35B-A3B** is bigger on disk than its name suggests: besides the 35B MoE, it carries a 20B n-gram table, so its 4-bit files are ~35–39 GB, not ~22 GB like Qwen3.6 35B-A3B.

---

## Community builds with fewer refusals

These are modified versions of the models above, made by independent uploaders. [01 · What uncensored means](01-what-uncensored-means.md) explains the methods. The short version:

| Method | What it does | Tag to look for |
|---|---|---|
| **abliterated** | Removes the "refusal direction" from the weights. No retraining. | `abliterated` |
| **heretic** | Abliteration with automatic tuning to keep the model as close to the original as possible. | `heretic`, `heresy` |
| **fine-tune** | Retrained on new data for a more neutral, steerable personality. | Dolphin, Hermes |

| Build | Method | Built by | Params | Q4 file | License | Good for | Links |
|---|---|---|---|---|---|---|---|
| **Qwen3.5 2B abliterated** 🖼 | abliterated | huihui-ai | 2B | 1.3 GB | `apache-2.0` | Phones | [card](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated) · [GGUF](https://huggingface.co/mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF) |
| **Qwen3.5 4B ARA heresy v2** 🖼 | heretic | MuXodious | 4B | 2.7 GB | `apache-2.0` | Phones, 8 GB laptops | [card](https://huggingface.co/MuXodious/Qwen3.5-4B-ARA-heresy-v2) · [GGUF](https://huggingface.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF) |
| **Dolphin X1 8B** | fine-tune | Dolphin (dphn) | 8B (Llama 3.1) | 4.9 GB | `llama3.1` | Steerable fine-tune, follows your system prompt | [card](https://huggingface.co/dphn/Dolphin-X1-8B) · [GGUF](https://huggingface.co/dphn/Dolphin-X1-8B-GGUF) |
| **Gemma 4 E4B abliterated** 🖼 | abliterated | huihui-ai | 4.5B effective | 5.3 GB | `apache-2.0` | Phones and laptops | [card](https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated) · [GGUF](https://huggingface.co/mradermacher/Huihui-gemma-4-E4B-it-abliterated-GGUF) |
| **Granite 4.2 8B abliterated** | abliterated | community (Lonelyguyse1) | 8.8B | 5.3 GB | `apache-2.0` | Work docs without the hedging | [card](https://huggingface.co/Lonelyguyse1/granite-4.2-8b-abliterated) · [GGUF](https://huggingface.co/mradermacher/granite-4.2-8b-abliterated-GGUF) |
| **Qwen3.5 9B abliterated** 🖼 | abliterated | huihui-ai | 9B | 5.6 GB | `apache-2.0` | 8–12 GB GPUs | [card](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated) · [GGUF](https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF) |
| **Qwen3.5 9B heretic v2** 🖼 | heretic | community (ansulev) | 9B | 5.6 GB | `apache-2.0` | 8–12 GB GPUs | [card](https://huggingface.co/ansulev/Qwen3.5-9B-heretic-v2) · [GGUF](https://huggingface.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF) |
| **Gemma 4 12B heretic 2** 🖼 | heretic | community (sh0ck0r) | 12B | 7.4 GB | `apache-2.0` | Fiction and frank answers on 12 GB | [card](https://huggingface.co/sh0ck0r/gemma-4-12B-it-heretic-2) · [GGUF](https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-2-GGUF) |
| **Hermes 4 14B** | fine-tune | Nous Research | 14B (Qwen3) | 9.0 GB | `apache-2.0` | 'Neutrally aligned' fine-tune, roleplay, reasoning | [card](https://huggingface.co/NousResearch/Hermes-4-14B) · [GGUF](https://huggingface.co/bartowski/NousResearch_Hermes-4-14B-GGUF) |
| **Dolphin Mistral 24B Venice Edition** | fine-tune | Dolphin (dphn) | 24B (Mistral Small) | 14.3 GB | `apache-2.0` | Steerable fine-tune, creative writing | [card](https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition) · [GGUF](https://huggingface.co/bartowski/cognitivecomputations_Dolphin-Mistral-24B-Venice-Edition-GGUF) |
| **gpt-oss 20B heretic** | heretic | p-e-w (Heretic author) | 21B / 3.6B active | 15.8 GB | `apache-2.0` | gpt-oss with fewer refusals (bigger file than the original) | [card](https://huggingface.co/p-e-w/gpt-oss-20b-heretic) · [GGUF](https://huggingface.co/bartowski/p-e-w_gpt-oss-20b-heretic-GGUF) |
| **Inkling 2 Mini Uncensored** 🖼 | abliterated | AtomicChat | 26.4B / 3.4B active | 16.5 GB | `apache-2.0` | Newest MoE with fewer refusals | [card](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF) |
| **Qwen3.8 27B abliterated** 🖼 | abliterated | huihui-ai | 27B | 16.6 GB | `apache-2.0` | Most-downloaded abliterated model right now | [card](https://huggingface.co/Qwen/Qwen3.8-27B) · [GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF) |
| **Gemma 4 26B-A4B heretic** 🖼 | heretic | community (coder3101) | 25.2B / 3.8B active | 16.8 GB | `apache-2.0` | Fast and frank on 24 GB / Macs | [card](https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic) · [GGUF](https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-heretic-GGUF) |
| **Gemma 4 31B heretic** 🖼 | heretic | community (coder3101) | 31B | 18.7 GB | `apache-2.0` | Top scorer for 24 GB / 32 GB Macs | [card](https://huggingface.co/coder3101/gemma-4-31B-it-heretic) · [GGUF](https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-GGUF) |
| **Qwen3.6 35B-A3B abliterated** 🖼 | abliterated | huihui-ai | 35B / 3B active | 21.7 GB | `apache-2.0` | Fast MoE with fewer refusals | [card](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) · [GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF) |
| **Hermes 4.3 36B** | fine-tune | Nous Research | 36B (Seed-OSS) | 21.8 GB | `apache-2.0` | 'Neutrally aligned', strong reasoning, 32 GB Macs | [card](https://huggingface.co/NousResearch/Hermes-4.3-36B) · [GGUF](https://huggingface.co/NousResearch/Hermes-4.3-36B-GGUF) |
| **Qwen4 35B-A3B Uncensored** 🖼 | abliterated | AtomicChat | 35B / 3B active (+20B n-gram table) | 38.6 GB (2 files) | `apache-2.0` | Newest Qwen, fewer refusals; 48 GB+ | [card](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF) |
| **Nemotron 3.5 Bolt 74B-A9B Uncensored** 🖼 | abliterated | AtomicChat | 74B / 9B active | 51.7 GB (2 files) | `openmdw-1.1` | 64 GB Macs / multi-GPU | [card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16) · [GGUF](https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-GGUF) |

**Picked for:** known uploaders, an official base model, a public model card, a GGUF from an established quantizer (mradermacher, bartowski, unsloth) or the builder's own GGUF, and a name that describes the model rather than advertising what it's "for". There are thousands of other builds; many have names that are a red flag on their own.

**Before you download any community build:**
1. Open its **model card**. Does it name the base model and the method? No card means no.
2. Download **GGUF files** only. They're data, not code. Never run a repo that asks for `trust_remote_code` or ships `.py`/`.exe` files just to chat.
3. Compare it with the official model on the same questions ([prompts/over-refusal-check.md](../prompts/over-refusal-check.md)). If it got noticeably dumber, go back.

---

## How to download one

**Ollama** can pull a GGUF straight from Hugging Face ([Hugging Face docs](https://huggingface.co/docs/hub/ollama)):

```bash
ollama run hf.co/bartowski/Qwen_Qwen3.5-9B-GGUF:Q4_K_M
```

**LM Studio:** search the model name in the Discover tab, pick the `Q4_K_M` file.
**Jan / KoboldCpp / llama.cpp:** download the `.gguf` file from the GGUF link and open it.
**Phone (PocketPal):** search the GGUF repo name inside the app. See [07 · Phone](07-phone.md).

Models split into several files (marked "2 files" above) need llama.cpp or LM Studio. Check your runner's docs before you download 40 GB.

Next: [04 · Runners](04-runners.md)

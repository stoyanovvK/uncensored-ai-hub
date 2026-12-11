# 02 · What can my computer run?

One number decides almost everything: **how much fast memory the model can use**. Call it your *budget*.

| Your machine | Budget (rule of thumb) | Why |
|---|---|---|
| PC/laptop with an NVIDIA or AMD graphics card | **VRAM minus ~1 GB** | The model runs on the card. The screen and apps already use part of it |
| Mac with Apple Silicon (M1 and newer) | **~70% of RAM** | Memory is shared between CPU and GPU; macOS keeps the rest for itself |
| PC/laptop without a graphics card | **~55% of RAM** | It works, but on the CPU, so it's slower. Stick to small models |
| Phone | **~45–50% of RAM** | The OS and other apps need the rest. See [07 · Phone](07-phone.md) |

These are estimates, not specs. Run `python3 tools/check.py` and it reads your real numbers. It only reads; it installs nothing.

**A model fits when:** Q4 file size + ~1.5 GB (for the conversation and buffers) ≤ your budget. A longer conversation memory (context) needs more on top: see "Context" below.

---

## Pick by tier

Sizes are real Q4 file sizes from Hugging Face (checked 2026-12-11). Full list with licenses: [03 · Models](03-models.md).

| Tier | Typical machine | Budget | Best official pick | Fewer-refusals pick |
|---|---|---|---|---|
| 📱 **Pocket** | Phone with 6–8 GB RAM | 2.5–4 GB | Qwen3.5 2B (1.3 GB) | Qwen3.5 2B abliterated (1.3 GB) |
| 💻 **Starter** | 8 GB laptop or Mac | ~5 GB | Qwen3.5 4B (3.0 GB) | Qwen3.5 4B ARA heresy v2 (2.7 GB) |
| 💻 **Everyday** | 16 GB Mac, 8 GB graphics card | ~7–11 GB | Gemma 4 12B (7.7 GB), Qwen3.5 9B (6.2 GB) | Gemma 4 12B heretic 2 (7.4 GB), Qwen3.5 9B heretic v2 (5.6 GB) |
| 🎮 **Gamer** | 12 GB card (RTX 3060 12 GB…) | ~11 GB | Ministral 3 14B (8.2 GB) | Hermes 4 14B (9.0 GB) |
| 🎮 **Gamer+** | 16 GB card (4060 Ti 16 GB…), 24 GB Mac | ~15–17 GB | gpt-oss 20B (11.7 GB) | gpt-oss 20B heretic (15.8 GB, 24 GB Mac), Dolphin Mistral 24B (14.3 GB, tight on 16 GB) |
| 🔥 **Enthusiast** | 24 GB card (3090/4090/5090), 32 GB Mac | ~22 GB | Gemma 4 31B (19.6 GB), Qwen3.8 27B (17.4 GB) | Gemma 4 31B heretic (18.7 GB), Qwen3.8 27B abliterated (16.6 GB) |
| 🖥 **Workstation** | 48 GB Mac, 2× 24 GB cards | ~33 GB | Qwen3.6 35B-A3B (22.3 GB), Hermes 4.3 36B (21.8 GB) | Qwen3.6 35B-A3B abliterated (21.7 GB) |
| 🏔 **Summit** | 64 GB Mac | ~45 GB | Llama 3.3 70B (42.5 GB), Qwen4 35B-A3B (35.2 GB) | Qwen4 35B-A3B Uncensored (38.6 GB) |
| 🛰 **Orbit** | 96–128 GB Mac | ~70–90 GB | gpt-oss 120B (62.8 GB) | Nemotron 3.5 Bolt 74B-A9B Uncensored (51.7 GB) |

"Fits" isn't the same as "fast". Speed depends on memory bandwidth: a graphics card is fastest, Apple Silicon is close behind on the Pro/Max/Ultra chips, a CPU is slowest. Mixture-of-experts models (the ones with "A3B", "A4B" in the name) are much faster than dense models of the same file size.

---

## Quantization in one minute

Models are published in full precision (16 bits per weight) and shrunk ("quantized") for home use. The names tell you how much:

| Name | Bits per weight (approx.) | Quality vs. original | When to use |
|---|---|---|---|
| `Q8_0` | 8 | Practically identical | You have memory to spare |
| `Q6_K` | 6.5 | Very close | Small models where every bit counts |
| **`Q4_K_M`** | ~4.8 | Small loss, usually unnoticeable in chat | **The default. Start here** |
| `IQ4_XS` / `Q4_K_S` | ~4.3 | A bit more loss | Squeeze a bigger model in |
| `Q3_K_M` / `IQ3_M` | ~3.5–3.9 | Noticeable on hard tasks | Only to fit a much bigger model |
| `Q2_K` | ~2.6–3 | Clearly worse | Last resort |

Rule of thumb: **a bigger model at Q4 beats a smaller model at Q8.** Going below Q3 usually isn't worth it.

---

## Context: the hidden memory cost

*Context* is how much of the conversation the model can see at once, in tokens (~0.75 words each). It costs memory on top of the model file, and the cost grows with length.

- **Ollama** picks the default for you based on VRAM: **4K tokens under 24 GB, 32K at 24–48 GB, 256K at 48 GB+** ([Ollama docs](https://docs.ollama.com/context-length)). 4K is about 3,000 words: long chats "forget" how they started. Raise it with the context slider in the Ollama app, `OLLAMA_CONTEXT_LENGTH=16384 ollama serve`, or `PARAMETER num_ctx 16384` in a Modelfile. (Heads-up: Ollama's Modelfile reference still lists an older 2048 default. The context-length page is the current one.)
- **LM Studio / Jan / KoboldCpp** show a context setting when you load a model.
- Start with **8K–16K** for chat. Go to 32K+ only if your budget has room left after the model loads. If the model suddenly gets very slow, the context pushed it out of fast memory: lower it.

Next: [03 · Models](03-models.md)

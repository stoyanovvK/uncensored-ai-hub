# 07 · On your phone: offline AI in your pocket

Modern phones run small models well. No computer, no terminal, no account.

**App:** [PocketPal AI](https://github.com/a-ghorbani/pocketpal-ai), free, open source (MIT), built on llama.cpp. [App Store](https://apps.apple.com/us/app/pocketpal-ai/id6502579498) · [Google Play](https://play.google.com/store/apps/details?id=com.pocketpalai). Latest v1.25.1 (2026-12-02). In its own words, "every prompt, response, and document stays on your device unless you turn on an online feature".

## Which model for my phone?

A phone needs most of its RAM for the system, so keep the model file under **~45% of RAM on iPhone** and **~50% on Android** (rule of thumb). Check your phone's RAM on its spec sheet.

| Phone RAM | Max file (approx.) | Official pick | Fewer-refusals pick |
|---|---|---|---|
| 4 GB | ~1.8 GB | Qwen3.5 2B · 1.3 GB | Qwen3.5 2B abliterated · 1.3 GB |
| 6 GB | ~2.7–3 GB | Qwen3.5 2B · 1.3 GB (smooth) or Qwen3.5 4B · 3.0 GB (Android) | Qwen3.5 4B ARA heresy v2 · 2.7 GB |
| 8 GB | ~3.6–4 GB | Qwen3.5 4B · 3.0 GB | Qwen3.5 4B ARA heresy v2 · 2.7 GB |
| 12 GB+ | ~5.4–6 GB | Gemma 4 E4B · 5.0 GB (also reads images) | Gemma 4 E4B abliterated · 5.3 GB |

Exact repos and files: [03 · Models](03-models.md). All of the above are Apache-2.0.

Bigger isn't always better on a phone: a 4B model answers noticeably faster than an 8B one and drains less battery. Start small.

## 4 steps in PocketPal

1. **Install** PocketPal AI from the App Store or Google Play.
2. **Get the model:** open the menu → *Models* → **+** → *Hugging Face*, search the GGUF repo name (e.g. `mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF`), and download the `Q4_K_M` file.
3. **Set a system prompt:** in *Pals*, create an assistant pal, pick your model, paste a prompt from [prompts/system-prompts.md](../prompts/system-prompts.md).
4. **Airplane mode test:** turn on airplane mode and ask something. It answers from your phone.

> PocketPal can also run a local API server ("Plus" feature) with an "Allow other devices on the network" toggle. Leave that toggle off unless you know you need it.

## No terminal? Ask any chat AI

Paste this into any assistant (ChatGPT, Claude, Gemini, Grok, GrokBot…). It only *asks* for advice. Nothing gets installed:

```
I want to run an AI model offline on my phone with the free PocketPal AI app.
My phone is: [model name]. Help me:
1. Find its RAM from the official spec sheet, and tell me your source.
2. Pick a model file under 45% of that RAM (iPhone) or 50% (Android) from this list:
   https://github.com/stoyanovvK/uncensored-ai-atlas/blob/main/guides/03-models.md
3. Give me the exact Hugging Face repo and file name, then the 4 PocketPal steps.
Don't guess numbers. If you can't verify something, say so.
```

Next: [08 · Hosted AI policies](08-hosted-policies.md)

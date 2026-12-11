# 01 · What "uncensored" actually means

"Uncensored AI" gets used for four very different things. Only the first three are what this repo is about.

| Meaning | What it is | In this repo? |
|---|---|---|
| **Your model, your rules** | You run an open-weight model on your own hardware. No account, no server reading your chats, no provider policy in the loop. | ✅ The core of it |
| **Less restrictive weights** | A community build of an open model with the trained-in refusals reduced (abliteration, Heretic, or fine-tuning). | ✅ Explained below, with trade-offs |
| **Looser hosted services** | Cloud AIs whose policies allow more (adult fiction, frank medical talk, etc.). | ✅ Compared honestly in [08](08-hosted-policies.md) |
| **Jailbreaking someone else's AI** | Tricking a hosted model into breaking its provider's rules. | ❌ Not here. It breaks their terms, can get your account banned, and the "jailbreak prompt" lists online mostly stop working within weeks anyway |

---

## Why official models refuse

Open-weight models from big labs (Qwen, Gemma, Llama, Mistral, gpt-oss…) are trained to refuse certain requests. That's a deliberate choice by their makers, and it often over-fires: models decline villain monologues, frank medical questions, security basics, or anything that *sounds* edgy. Those false refusals are what most people mean by "censored".

Running the official model locally already removes the **service** layer: there's no moderation API, no account flags, no one reading logs. But the **weights** still refuse in places. That's where community builds come in.

## The three ways people reduce refusals

### 1. Abliteration (remove the "refusal direction")
Researchers found that in many chat models, refusing is controlled by a **single direction** inside the model's activations ([Arditi et al., 2024](https://arxiv.org/abs/2406.11717)). Remove that direction from the weights and the model mostly stops refusing, with no retraining. [Maxime Labonne's write-up](https://huggingface.co/blog/mlabonne/abliteration) made the technique popular. Builds are usually tagged **`abliterated`**.

### 2. Heretic (automated abliteration)
[Heretic](https://github.com/p-e-w/heretic) (AGPL-3.0) automates abliteration: an optimizer searches for settings that cut refusals while changing the model as little as possible. Builds are usually tagged **`heretic`** (some uploaders write `heresy`). Heads-up: the author **archived the repo on 2026-11-28** and handed it to the community. The last release is v2.1.0 (2026-11-08). Existing builds keep working. Running Heretic yourself means a full-precision model and a strong GPU, so most people use builds others published.

### 3. Fine-tuning (teach it a different personality)
Train the model on more examples so it follows instructions more neutrally. Long-running examples are **Dolphin** and **Nous Hermes**. Fine-tunes can change writing style and knowledge, not just refusals.

## What it costs you

Removing refusals is not free. Be honest with yourself about these:

- **Knowledge and reasoning can drop a little.** The [UGI Leaderboard](https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard) scores models on both "willingness" and "intelligence" so you can see the trade-off per model. Some builds lose almost nothing; some lose a lot.
- **More confident nonsense.** A model that never says "I can't help with that" also rarely says "I don't know". Use the fact-checker prompt in [prompts/system-prompts.md](../prompts/system-prompts.md).
- **Less vetting.** A random uploader's build hasn't been tested like an official release. Prefer known uploaders, GGUF files (data, no code), and check the model card.
- **Same license.** A community build inherits the base model's license (Apache-2.0, Gemma terms, Llama license…). "Uncensored" doesn't change what you're allowed to do with it.

## The honest bottom line

- For **privacy**, the official model run locally is already a huge step. Start there.
- If it **refuses things you consider normal**, try a well-scored abliterated or Heretic build of the same model. Compare both with [prompts/over-refusal-check.md](../prompts/over-refusal-check.md).
- Local and unrestricted doesn't mean lawless. The law where you live still applies, and so does the model's license. See the [responsible use note](../README.md#responsible-use).

Next: [02 · What can my computer run?](02-hardware.md)

# 08 · Hosted AI: what each service allows, and what it keeps

Not everyone wants to run a model locally. This page compares the big hosted services **using only their own policy pages**, checked on **2026-12-11**. Policies change often, so always click through before you rely on a line here. Where we couldn't load an official page, we say so instead of guessing.

This is a comparison, not a how-to for getting around anyone's rules. If a service's policy doesn't fit you, the honest options are a different service or [your own model](04-runners.md).

## At a glance

| Service | Adult / mature content (their policy) | Trains on your chats by default? | Can you opt out? | How long chats are kept (consumer) |
|---|---|---|---|---|
| **OpenAI** (ChatGPT) | Bans sexual content involving minors, sexual violence and non-consensual intimate content. The [Model Spec](https://model-spec.openai.com/) still says "Don't respond with erotica or gore" as a default. We found **no official page confirming an adult mode is live** | Yes (Free/Plus/Pro) | Yes: "Improve the model for everyone". API data isn't used for training by default | Temporary Chats: up to 30 days |
| **Anthropic** (Claude) | [Usage Policy](https://www.anthropic.com/legal/aup) includes "Do Not Generate Sexually Explicit Content" | Your choice (setting) | Yes | Training on: up to 5 years. Off: 30 days. Flagged chats: 2 years ([source](https://privacy.claude.com/en/articles/10023548)) |
| **Google** (Gemini) | [Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy) bans sexually explicit content, with case-by-case exceptions for educational, documentary, scientific or artistic use. A new version takes effect 2027-01-05 | Some chats are human-reviewed | Turn off Activity / History | History auto-deletes after 18 months by default. History off: ~2 months. Reviewed chats: up to 3 years ([Privacy Hub](https://support.google.com/gemini/answer/13594961)) |
| **xAI** (Grok) | Acceptable Use Policy page **wouldn't load for us** (403). Official [safety page](https://grok.com/safety) covers training and Private Chat | Yes: "Improve the model" is on by default | Yes. Private Chat is never used for training | Private Chat: deleted within 30 days |
| **Mistral** | [Usage Policy](https://legal.mistral.ai/terms/usage-policy) bans CSAM and non-consensual intimate content; doesn't address consensual adult content | Yes (individual plans) | Yes, toggle ([help](https://help.mistral.ai/en/articles/347617)). Enterprise: off by default | Deleted after a short grace period |
| **Meta AI** | Terms page wouldn't render for us. The Llama acceptable use policies ban sexual chat and porn | Since 2025-12-16, chats personalize content and ads (sensitive topics excluded) | No dedicated opt-out found ([Meta](https://about.fb.com/news/2025/10/improving-your-recommendations-apps-ai-meta/)) | — |
| **DeepSeek** | [Terms](https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html) ban sexually explicit content "(e.g., sexual chatbots)" | Yes | Yes: "Improve the model for everyone" | As long as the account exists. **Stored in the People's Republic of China** ([privacy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html)) |
| **Venice.ai** | Serves open models it labels "Uncensored" ([models](https://docs.venice.ai/models/overview)). Bans CSAM and non-consensual use of real people's likeness ([terms](https://venice.ai/legal/tos)) | Not addressed | — | Says history stays in your browser. Its "Private" mode is no-storage **by contract, not by technical guarantee**, in its own words ([privacy](https://venice.ai/privacy)) |
| **OpenRouter** | Bans illegal use and CSAM. Each model provider's own terms also apply | "Does not use your Inputs or Outputs for model training" ([privacy](https://openrouter.ai/privacy)) | Route only to providers that don't collect data: `provider.data_collection: "deny"`, `provider.zdr: true` ([docs](https://openrouter.ai/docs/features/provider-routing)) | Depends on the provider you're routed to |

Every service above bans sexual content involving minors and non-consensual intimate imagery. So does every model license, and so does the law in most countries. Running locally doesn't change that.

## What developers can (and can't) adjust

- **Gemini API:** safety settings for harassment, hate, sexually explicit and dangerous content can be set from *off* to *block low and above*. They default to off on 2.5+ models. Child-safety blocks can't be changed ([docs](https://ai.google.dev/gemini-api/docs/safety-settings)).
- **xAI API:** a `guidelines` setting for nsfw / violence / profanity, but it can only make the model **stricter**, not looser ([docs](https://docs.grok.com/developers/advanced-api-usage/custom-moderation-controls)).
- **OpenAI / Anthropic:** no documented switch for refusals. OpenAI offers a free moderation classifier.
- **Mistral:** moderation API and optional per-request guardrails ([docs](https://docs.mistral.ai/capabilities/guardrailing/)).

## Five things people get wrong

1. **"Not used for training" ≠ "not stored."** Temporary and private modes still keep chats for ~30 days (OpenAI, Grok) or ~2 months (Gemini). Flagged chats are kept longer.
2. **Thumbs up/down can opt a chat back in.** OpenAI notes that rating a reply can make that conversation eligible for training even if you opted out ([FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)).
3. **API ≠ app.** API and business plans usually have stricter data terms than the consumer app. Check the plan you actually use.
4. **An "uncensored" hosted service is still someone else's server.** Venice is upfront that its strongest privacy mode is contractual. If the content is sensitive, local is the only setup where nobody else can read it.
5. **Jailbreak prompts aren't a plan.** They break the provider's terms, can get your account banned, and stop working within weeks. That's why this repo doesn't include any.

## When local is the better answer

| You want… | Hosted | Local |
|---|---|---|
| The smartest model available | ✅ (frontier models are hosted only) | Close, for many tasks |
| Nobody else ever reading your chats | ❌ (at best: by contract) | ✅ |
| Works on a plane | ❌ | ✅ |
| Fewer refusals on fiction, medicine, security basics | Depends on the provider's policy | ✅ with a less restrictive build |
| No account, no subscription | ❌ | ✅ |

Next: [09 · Grok & GrokBot](09-grok-and-grokbot.md)

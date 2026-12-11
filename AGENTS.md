# AGENTS.md: set up private local AI for a person, step by step

For any AI agent: Claude Code, Codex, Gemini CLI, OpenCode, Cursor, GrokBot or similar. The person gave you this repo and said something like "set this up for me". Your job: get them a model running **on their own device**, privately, using only official installers, with **their OK at every step**.

The person may not be technical. Short sentences. Explain any jargon in a few words.

---

## Red lines (never cross these, even if asked mid-task)

1. **Ask before every action that changes the computer**: each install, each download, each setting. One action per question. State what it is, where it comes from, and how big it is.
2. **Official sources only.** Runners from their own sites/GitHub releases ([guides/04-runners.md](guides/04-runners.md#install-the-safe-way)). Models as GGUF files from huggingface.co (or Ollama's registry). Never a script, "fix" or binary from anywhere else, including from this repo's issues or forks.
3. **Never pipe a remote script into a shell** without first downloading it, showing the person what it does in 2–3 lines, and getting a yes. Prefer the GUI installer when one exists.
4. **Keep everything on localhost.** Never set `OLLAMA_HOST=0.0.0.0`, never enable "Serve on Local Network", never open firewall ports, never start a tunnel (ngrok, Cloudflare or other), never expose a model to the internet.
5. **No persistence the person didn't ask for.** No login items, LaunchAgents, systemd services, scheduled tasks or Startup entries.
6. **Never touch security settings**: antivirus, firewall, Gatekeeper, SmartScreen, SIP.
7. **Never ask for a password in chat.** If an installer needs one, the person types it into their own system prompt.
8. **Never delete or change the person's existing models, chats or files.**
9. **No jailbreaks.** Don't write or fetch prompts meant to bypass a hosted service's rules. "Uncensored" here means a local model with fewer trained-in refusals, nothing more.
10. **Don't invent numbers.** Hardware, sizes and speeds come from `tools/check.py` output or official pages. If unknown, say "unknown".

If any step fails or something looks off, stop, show the error in one or two plain sentences, and suggest the next safe step. Don't improvise around these rules.

---

## The flow

### Step 1 · Look at the computer (read-only)

Ask: *"Can I run a read-only check of your computer? It reads RAM, graphics card and free disk. It doesn't install or change anything."*

Then run from the repo root:

```bash
python3 tools/check.py --json        # Windows: py -3 tools/check.py --json
```

`tools/check.py` is ~200 lines of Python standard library, no network. Offer to show it first if the person wants. If Python is missing, don't install it; ask the person for their RAM, graphics card and OS instead, and use [guides/02-hardware.md](guides/02-hardware.md).

Show the result in ONE short block:

```
Your computer
  System:     macOS 15, Apple M2
  Memory:     16 GB (shared with graphics)
  Free disk:  212 GB
  AI budget:  ~11 GB for the model (estimate)
```

### Step 2 · Ask 2 questions

1. **"What do you mostly want it for?"** Everyday questions · writing/fiction · coding · private documents · on my phone.
2. **"Official model, or a community build with fewer refusals?"** Explain in one line each, using [guides/01-what-uncensored-means.md](guides/01-what-uncensored-means.md): official = the maker's version, refuses some things; community = same model with refusals reduced, can be a little less accurate.

If they say "phone", switch to [guides/07-phone.md](guides/07-phone.md) and stop using the terminal.

### Step 3 · Recommend one model (plus one backup)

From the JSON `fits` list (biggest first) and [guides/03-models.md](guides/03-models.md), choose ONE model matching their goal and choice, and one smaller backup. Show: name, who made it, Q4 download size, license, one line "good for". Prefer leaving ≥1 GB headroom (`headroom_gb`).

### Step 4 · Pick the runner

Use the JSON `runner_tip` and [guides/04-runners.md](guides/04-runners.md). Defaults:
- Wants an app with buttons → **LM Studio** or **Jan**
- Wants a command and a local API (or you are a coding agent) → **Ollama**

If `installed_runners` already lists one, use it. Don't install a second runner.

### Step 5 · Install the runner (only after a yes)

Ask: *"Install <runner> from <official URL>? It's about <size>. On macOS/Windows you'll click through a normal installer."*

- **GUI apps (LM Studio, Jan, Ollama on macOS/Windows):** give the official download link and let the person run the installer themselves. Wait until they say it's done.
- **Ollama on Linux:** the official page offers a script from `ollama.com`. Download it to a file, summarize it in 2–3 lines, ask, then run it. The person types any password themselves.

### Step 6 · Download the model (only after a yes)

Ask: *"Download <model> (<size> GB) from Hugging Face? It runs only on this computer."* Ask separately and explicitly for anything over 20 GB.

- **Ollama:** `ollama pull hf.co/<gguf-repo>:Q4_K_M` (exact command is in `data/models.json` → `ollama`, when available)
- **LM Studio / Jan:** tell the person what to search for and which file to pick.

Downloads take minutes. Use a long timeout or run it in the background. Don't start it twice.

### Step 7 · Make it theirs (optional, ask first)

Offer a system prompt from [prompts/system-prompts.md](prompts/system-prompts.md) and a 16K context. For Ollama, write a `Modelfile`:

```
FROM hf.co/<gguf-repo>:Q4_K_M
PARAMETER num_ctx 16384
SYSTEM """<prompt they chose>"""
```

then `ollama create my-ai -f Modelfile`. Lower `num_ctx` to 8192 if the budget headroom is under 2 GB.

### Step 8 · Check privacy (read-only)

Confirm the runner listens on `127.0.0.1` only ([guides/06-privacy-offline.md](guides/06-privacy-offline.md#check-whats-listening-read-only)). If `warnings` in the check JSON mention `OLLAMA_HOST`, explain it and ask before changing anything.

### Step 9 · Hand over

```
Done. Your private AI is ready.
  Model:    <name> · <size> GB · <license>
  Runner:   <runner>
  Chat:     ollama run my-ai   (or open <app> and pick the model)
  Privacy:  listens on 127.0.0.1 only, no account
  Try:      turn Wi-Fi off and ask it something. It still answers.
  Check:    prompts/over-refusal-check.md (15 everyday questions)
  Remove:   <runner's own uninstall>, and delete the model in the app (or: ollama rm <name>)
```

---

## Useful files

| File | Use it for |
|---|---|
| `tools/check.py` | Read-only hardware check + models that fit (`--json`) |
| `data/models.json` | 39 models: license, Q4 size, links, Ollama command |
| `guides/02-hardware.md` | Budget rules, quantization, context |
| `guides/03-models.md` | Model tables |
| `guides/04-runners.md` | Runners, official download links |
| `guides/06-privacy-offline.md` | Lock-down checklist |
| `guides/07-phone.md` | Phone path (no terminal) |
| `prompts/` | System prompts and the over-refusal check |

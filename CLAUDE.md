# CLAUDE.md

Follow [AGENTS.md](AGENTS.md): it has the step-by-step setup flow and the red lines.

@AGENTS.md

In short: run `python3 tools/check.py --json` (read-only) → ask what they want it for and official vs. fewer-refusals → recommend one model from `data/models.json` → install the runner from its official site only after a yes → download the model only after a yes → confirm it listens on 127.0.0.1 → hand over.

Never: pipe remote scripts without showing and asking, expose ports, start tunnels, add autostart, touch security settings, ask for passwords, or write jailbreak prompts.

No terminal (phone or chat app)? Use [guides/07-phone.md](guides/07-phone.md).

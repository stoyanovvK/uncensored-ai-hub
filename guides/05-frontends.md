# 05 · Frontends: a nicer chat window on top

A *frontend* is just the interface. It doesn't run the model; it talks to a runner (Ollama, llama.cpp, LM Studio, KoboldCpp…) over its local API. You don't need one: LM Studio, Jan and Ollama's app already have a chat window. Add a frontend when you want more.

| Frontend | Best for | License | Default address | Watch out for | Latest |
|---|---|---|---|---|---|
| [Open WebUI](https://github.com/open-webui/open-webui) | A ChatGPT-style web app: multiple models, documents (RAG), users | Own "Open WebUI License" (BSD-3 style + a branding rule above 50 users) | `HOST` defaults to **`0.0.0.0:8080`** ⚠️ | Reachable from your network by default. Bind it to `127.0.0.1` (below) | v0.14.0 (2026-12-07) |
| [SillyTavern](https://github.com/SillyTavern/SillyTavern) | Characters, roleplay, long-form fiction, lorebooks | AGPL-3.0 | `127.0.0.1:8000` (`listen: false`) ✅ | Needs a backend (KoboldCpp, llama.cpp, Ollama…) | 1.19.1 (2026-11-19) |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | Chat with your files, agents, workspaces | MIT | Desktop: `127.0.0.1` ✅ | **Anonymous telemetry is on until you opt out** ⚠️ | v1.21.0 (2026-12-11) |
| Built-in UIs | Simple chat | (see runner) | local | Nothing extra to install | — |

## Keep them local

**Open WebUI with Docker:** publish the port to localhost only:
```bash
docker run -d -p 127.0.0.1:3000:8080 -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main
```
(The official README example uses `-p 3000:8080`, which listens on all interfaces. Adding `127.0.0.1:` keeps it on your machine.) Without Docker, set `HOST=127.0.0.1`. For air-gapped use, set `OFFLINE_MODE=True` ([FAQ](https://docs.openwebui.com/faq)); it then skips its update check and Hugging Face downloads.

**AnythingLLM:** turn telemetry off in the sidebar → *Privacy*, or set `DISABLE_TELEMETRY=true` ([README](https://github.com/Mintplex-Labs/anything-llm#telemetry--privacy)).

**SillyTavern:** leave `listen: false` in `config.yaml` unless you really need another device. If you do, use its whitelist and a password ([docs](https://docs.sillytavern.app/usage/remoteconnections/)).

## Connect a frontend to a runner

Point the frontend at the runner's local OpenAI-compatible address:

| Runner | Base URL |
|---|---|
| Ollama | `http://localhost:11434/v1` |
| LM Studio | `http://localhost:1234/v1` |
| llama.cpp | `http://127.0.0.1:9931/v1` |
| Jan | `http://127.0.0.1:1337/v1` |
| KoboldCpp | `http://localhost:5001/v1` |

Use any text as the API key unless you set one. Nothing here should ever point to a public address.

Next: [06 · Privacy & offline](06-privacy-offline.md)

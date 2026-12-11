# 06 · Privacy & offline: lock it down in 10 minutes

Running locally is private **by default only if nothing is listening to the outside world and nothing phones home**. This checklist gets you there. Each item links to the tool's own docs.

## The 10-point checklist

- [ ] **1. Runner listens on localhost only.** Ollama, LM Studio, llama.cpp, Jan and SillyTavern do by default. **KoboldCpp does not**: start it with `--host 127.0.0.1`. **Open WebUI does not**: see [05](05-frontends.md#keep-them-local).
- [ ] **2. `OLLAMA_HOST` is unset** (or `127.0.0.1`). Setting it to `0.0.0.0` exposes Ollama to your network ([FAQ](https://docs.ollama.com/faq)). `python3 tools/check.py` warns you if it's set.
- [ ] **3. LM Studio "Serve on Local Network" is off** (Developer tab → server settings, [docs](https://lmstudio.ai/docs/developer/core/server/settings)).
- [ ] **4. Ollama cloud is off**, if you only want local: set `OLLAMA_NO_CLOUD=1`, or `"disable_ollama_cloud": true` in `~/.ollama/server.json`, then restart ([FAQ](https://docs.ollama.com/faq)). Local use needs no account.
- [ ] **5. Telemetry is off** where it exists: AnythingLLM (on by default, opt out), Jan (asks at first launch), GPT4All (opt-in).
- [ ] **6. No tunnels.** Don't run ngrok, Cloudflare quick tunnels or "share" links to your model unless you fully understand that anyone with the address and key can use your machine. Nothing in this repo needs one.
- [ ] **7. No autostart you didn't choose.** Check for login items you didn't add: macOS *System Settings → General → Login Items*; Windows *Task Manager → Startup apps*; Linux `systemctl --user list-unit-files --state=enabled`.
- [ ] **8. Models are GGUF files from known uploaders.** GGUF is data. Avoid model repos that need `trust_remote_code` or ship executables.
- [ ] **9. Know where your chats live** (table below) and delete them when you want them gone.
- [ ] **10. The Wi-Fi test.** Turn Wi-Fi off, ask your model something. If it answers, the model is local. (Searching or downloading models still needs internet. Chatting doesn't.)

## Where chats are stored

| App | Where your chats go |
|---|---|
| Ollama (CLI) | The terminal session. The desktop app keeps its own chat history on your machine |
| LM Studio | Its local data folder. "Nothing you enter into LM Studio when chatting with LLMs leaves your device" ([docs](https://lmstudio.ai/docs/app/offline)) |
| Jan | Its local data folder (Settings shows the path) |
| Open WebUI | Its database in the Docker volume or data folder |
| SillyTavern | `data/` inside its folder |
| PocketPal | On the phone. "every prompt, response, and document stays on your device unless you turn on an online feature" ([README](https://github.com/a-ghorbani/pocketpal-ai)) |

## Check what's listening (read-only)

```bash
# macOS / Linux: what's listening, and on which address
lsof -nP -iTCP -sTCP:LISTEN | grep -Ei "ollama|lm|llama|kobold|jan|python|node"
```
```powershell
# Windows PowerShell
Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -in 11434,1234,9931,1337,5001,8080,8000,3000 }
```

`127.0.0.1` or `::1` = only this computer ✅. `0.0.0.0`, `*` or `::` = other devices can reach it ⚠️.

## Going fully offline

1. Download the runner and model(s) while online.
2. Turn off update checks in the app's settings if you want zero outbound traffic (LM Studio and Open WebUI document this; Open WebUI has `OFFLINE_MODE=True`).
3. Disconnect. Everything in [03](03-models.md) and [04](04-runners.md) works with no network once the file is on disk.

## Privacy is not anonymity

Local models protect **what you type** from providers. They don't hide that you downloaded a model, and they don't protect a computer someone else can access. Use disk encryption (FileVault, BitLocker, LUKS) if your chats are sensitive.

Next: [07 · Phone](07-phone.md)

#!/usr/bin/env python3
"""
check.py: which local AI models can this computer run?

READ-ONLY. This script:
  - reads your RAM, CPU type, free disk and (if present) NVIDIA/AMD/Apple GPU memory
  - reads ../data/models.json from this repo
  - prints the models that fit, and which runner to use

It does NOT download, install, change settings, open ports or go online.
Python 3.8+ standard library only. Read every line before you run it:
that's the point of keeping it short.

Usage:
  python3 tools/check.py            # human-readable
  python3 tools/check.py --json     # for AI agents
  python3 tools/check.py --budget 12   # pretend you have 12 GB for the model
"""
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

GB = 1024 ** 3
HERE = Path(__file__).resolve().parent
MODELS = HERE.parent / "data" / "models.json"


def run(cmd):
    """Run a local read-only query command (e.g. nvidia-smi). Returns '' if it is missing."""
    if not shutil.which(cmd[0]):
        return ""
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        return ""


def total_ram_gb():
    system = platform.system()
    try:
        if system == "Darwin":
            return int(run(["sysctl", "-n", "hw.memsize"])) / GB
        if system == "Linux":
            with open("/proc/meminfo") as f:
                for line in f:
                    if line.startswith("MemTotal:"):
                        return int(line.split()[1]) * 1024 / GB
        if system == "Windows":
            import ctypes

            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                            ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                            ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                            ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
            m = MEMORYSTATUSEX()
            m.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            return m.ullTotalPhys / GB
    except Exception:
        pass
    return 0.0


def gpus():
    """List of (name, vram_gb). Empty if none found or unknown."""
    found = []
    out = run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"])
    for line in out.splitlines():
        if "," in line:
            name, mib = line.rsplit(",", 1)
            try:
                found.append((name.strip(), int(float(mib)) / 1024))
            except ValueError:
                pass
    if not found and platform.system() == "Linux":  # AMD cards expose VRAM in sysfs
        for p in Path("/sys/class/drm").glob("card*/device/mem_info_vram_total"):
            try:
                found.append(("AMD GPU (" + p.parts[4] + ")", int(p.read_text()) / GB))
            except Exception:
                pass
    return found


def machine():
    system = platform.system()
    arch = platform.machine().lower()
    ram = total_ram_gb()
    apple = system == "Darwin" and arch in ("arm64", "aarch64")
    cards = gpus()
    if apple:
        mode = "apple-silicon"
        budget = ram * 0.70  # rule of thumb: macOS lets the GPU use roughly 2/3 to 3/4 of unified memory
    elif cards:
        mode = "gpu"
        budget = max(v for _, v in cards) - 1.0  # leave ~1 GB for the screen and other apps
    else:
        mode = "cpu-only"
        budget = ram * 0.55  # leave room for the OS and your browser
    free_disk = shutil.disk_usage(str(Path.home())).free / GB
    return {
        "os": system + " " + platform.release(),
        "arch": arch,
        "ram_gb": round(ram, 1),
        "gpus": [{"name": n, "vram_gb": round(v, 1)} for n, v in cards],
        "mode": mode,
        "budget_gb": round(max(budget, 0), 1),
        "free_disk_gb": round(free_disk, 1),
        "installed_runners": [r for r in ("ollama", "lms", "llama-server", "llama-cli", "jan", "koboldcpp")
                              if shutil.which(r)],
        "ollama_host_env": os.environ.get("OLLAMA_HOST", ""),
    }


def fits(models, budget, free_disk):
    """A model fits when its Q4 file + ~1.5 GB for context and buffers fits the budget, and the disk has room."""
    ok = []
    for m in models:
        size = m.get("q4_gb")
        if not size:
            continue
        need = size + 1.5
        if need <= budget and size + 5 <= free_disk:
            ok.append(dict(m, headroom_gb=round(budget - need, 1)))
    # Biggest that fits first: within a family, more parameters usually means smarter.
    ok.sort(key=lambda m: m["q4_gb"], reverse=True)
    return ok


def runner_tip(info):
    if info["mode"] == "apple-silicon":
        return "LM Studio (easiest, has MLX) or Ollama. See guides/04-runners.md"
    if info["mode"] == "gpu":
        return "Ollama or LM Studio; llama.cpp if you want full control. See guides/04-runners.md"
    return "Jan or LM Studio (GUI) or llama.cpp; stick to small models. See guides/04-runners.md"


def main(argv):
    as_json = "--json" in argv
    info = machine()
    if "--budget" in argv:
        info["budget_gb"] = float(argv[argv.index("--budget") + 1])
        info["mode"] += " (budget overridden)"
    try:
        models = json.loads(MODELS.read_text(encoding="utf-8"))["models"]
    except Exception as e:
        print("Could not read %s: %s" % (MODELS, e), file=sys.stderr)
        return 1
    ok = fits(models, info["budget_gb"], info["free_disk_gb"])
    warnings = []
    host = info["ollama_host_env"]
    if host and not host.startswith(("127.0.0.1", "localhost", "[::1]")):
        warnings.append("OLLAMA_HOST is set to %r: Ollama may be reachable from other devices. "
                        "Unset it to keep Ollama local-only (guides/06-privacy-offline.md)." % host)
    result = {"computer": info, "runner_tip": runner_tip(info), "fits": ok, "warnings": warnings,
              "note": "Estimates. Real speed depends on your exact hardware. Nothing was installed or changed."}
    if as_json:
        print(json.dumps(result, indent=2))
        return 0

    print("\nYour computer")
    print("  System:     %s (%s)" % (info["os"], info["arch"]))
    print("  RAM:        %.1f GB" % info["ram_gb"])
    if info["gpus"]:
        for g in info["gpus"]:
            print("  GPU:        %s, %.1f GB VRAM" % (g["name"], g["vram_gb"]))
    elif info["mode"].startswith("apple"):
        print("  GPU:        Apple Silicon (shares RAM)")
    else:
        print("  GPU:        none found (runs on CPU, slower)")
    print("  Free disk:  %.0f GB" % info["free_disk_gb"])
    print("  AI budget:  ~%.1f GB for the model (estimate)" % info["budget_gb"])
    if info["installed_runners"]:
        print("  Found:      " + ", ".join(info["installed_runners"]))
    print("\nRunner: " + result["runner_tip"])
    print("\nModels that fit (biggest first, Q4 file size):")
    if not ok:
        print("  None from the list. Try a phone-size model or see guides/02-hardware.md")
    for m in ok[:12]:
        tag = "uncensored" if m.get("kind") == "uncensored" else "official"
        print("  %-44s %5.1f GB  %-10s %s" % (m["name"][:44], m["q4_gb"], tag, m.get("license", "")))
    if len(ok) > 12:
        print("  ...and %d more (use --json to see all)" % (len(ok) - 12))
    for w in warnings:
        print("\n! " + w)
    print("\n" + result["note"] + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

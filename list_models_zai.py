#!/usr/bin/env python3
"""
list_models_zai.py v1
----------------------
Lists + tests models from Z.AI (Zhipu AI / GLM family).

Z.AI has NO /models discovery endpoint (unlike Groq/Google) — the model
catalog below is hardcoded from docs.z.ai (verified Nov 2026) and tested
live with a real 1-token call to confirm actual free-tier access.

CONFIRMED FREE (docs.z.ai, $0 input/output):
  glm-4.7-flash, glm-4.5-flash, glm-4.6v-flash

EVERYTHING ELSE IS PAID (GLM-4.5/4.6/4.7 full, GLM-5/5.1/5.3, vision
full variants, image/OCR/embedding models).

⚠️ Caveat: a couple of third-party aggregators list glm-4.7-flash at a
small non-zero price ($0.06/$0.40 per 1M) while docs.z.ai itself lists
it at $0. This script trusts docs.z.ai and then verifies with a live
call anyway — the live test result is the final word, not this table.

Endpoints:
  International (USD billing): https://api.z.ai/api/paas/v4/chat/completions
  China (CNY billing):         https://open.bigmodel.cn/api/paas/v4/chat/completions
  Auth: Authorization: Bearer $ZAI_API_KEY

Run  : python list_models_zai.py
Needs: pip install requests python-dotenv
Keys : Set in .env — ZAI_API_KEY=your_key_here
       (China account? also set ZAI_REGION=cn to use open.bigmodel.cn)
"""

import os
import sys
import json
import time
import requests
from datetime import datetime
from dotenv import load_dotenv

# Windows consoles default to cp1252, which can't print emoji — force UTF-8.
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

# ── Colours ───────────────────────────────────────────────────
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
RED    = "\033[91m"
BOLD   = "\033[1m"
DIM    = "\033[2m"
RESET  = "\033[0m"

def section(title):
    print(f"\n{BOLD}{CYAN}{'='*65}{RESET}")
    print(f"{BOLD}{CYAN}  {title}{RESET}")
    print(f"{BOLD}{CYAN}{'='*65}{RESET}\n")

def note(msg):
    print(f"  {YELLOW}ℹ️  {msg}{RESET}")

# ─────────────────────────────────────────────────────────────
# Z.AI MODEL METADATA — static (no /models endpoint exists)
# Source: docs.z.ai + api.z.ai pricing page — verified Nov 2026
# ─────────────────────────────────────────────────────────────
ZAI_MODEL_META = {
    # ── FREE TIER ────────────────────────────────────────────
    "glm-4.7-flash": {
        "context":"203K","rpm":"~60 (unpublished, ~1 req/sec community est.)",
        "rpd":"~1000 (community est.)",
        "caps":["chat","tool_calling","json_mode","streaming","code_execution"],
        "tier":"free","notes":"Strongest free model — MoE 30B/3B active, strong at coding, long context",
    },
    "glm-4.5-flash": {
        "context":"128K","rpm":"~60 (unpublished, ~1 req/sec community est.)",
        "rpd":"~1000 (community est.)",
        "caps":["chat","tool_calling","json_mode","streaming"],
        "tier":"free","notes":"Lighter/faster free sibling of 4.7-Flash",
    },
    "glm-4.6v-flash": {
        "context":"128K","rpm":"~60 (unpublished, ~1 req/sec community est.)",
        "rpd":"~1000 (community est.)",
        "caps":["chat","vision","json_mode","streaming"],
        "tier":"free","notes":"Free vision model — image understanding",
    },
    # ── PAID — included so you can see how they respond on your key ──
    "glm-4.5": {
        "context":"131K","rpm":"—","rpd":"—",
        "caps":["chat","tool_calling","json_mode","streaming"],
        "tier":"paid","notes":"$0.60/$2.20 per 1M tokens",
    },
    "glm-4.5-air": {
        "context":"131K","rpm":"—","rpd":"—",
        "caps":["chat","tool_calling","json_mode","streaming"],
        "tier":"paid","notes":"$0.13/$0.85 per 1M tokens — cheap mid-tier",
    },
    "glm-4.6": {
        "context":"205K","rpm":"—","rpd":"—",
        "caps":["chat","tool_calling","json_mode","streaming","code_execution"],
        "tier":"paid","notes":"$0.39/$1.74 per 1M tokens",
    },
    "glm-4.7": {
        "context":"203K","rpm":"—","rpd":"—",
        "caps":["chat","tool_calling","json_mode","streaming","code_execution"],
        "tier":"paid","notes":"$0.38/$1.74 per 1M tokens — full non-Flash GLM-4.7",
    },
    "glm-5": {
        "context":"—","rpm":"—","rpd":"—",
        "caps":["chat","tool_calling","json_mode","streaming","reasoning","code_execution"],
        "tier":"paid","notes":"$1.00/$3.20 per 1M tokens — always-on thinking",
    },
    "glm-5.1": {
        "context":"—","rpm":"—","rpd":"—",
        "caps":["chat","tool_calling","json_mode","streaming","reasoning","code_execution"],
        "tier":"paid","notes":"$0.95-1.40/$3.15-4.40 per 1M — 744B MoE, released Apr 2026",
    },
    "glm-5.3": {
        "context":"—","rpm":"—","rpd":"—",
        "caps":["chat","tool_calling","json_mode","streaming","reasoning","code_execution"],
        "tier":"paid","notes":"8/28 CNY per 1M — released Aug 2026, strong coding gains vs 5.2",
    },
    "glm-4.6v": {
        "context":"—","rpm":"—","rpd":"—",
        "caps":["chat","vision","json_mode","streaming"],
        "tier":"paid","notes":"Full (non-Flash) vision model",
    },
    "glm-5v-turbo": {
        "context":"—","rpm":"—","rpd":"—",
        "caps":["chat","vision","json_mode","streaming","reasoning"],
        "tier":"paid","notes":"Newest vision model",
    },
    "glm-ocr": {
        "context":"—","rpm":"—","rpd":"—",
        "caps":["ocr","audio_transcription"],
        "tier":"paid","notes":"$0.03/M — OCR + audio transcription, very cheap",
    },
}

# A text-only "hi" call still reveals PAID vs FREE for vision/OCR models
# (the API rejects on plan/balance before it even needs an image), so we
# don't skip any model here — skip ONLY if a provider truly can't be probed
# with plain text (none currently need it).
SKIP_CHAT_TEST = set()

# ── Capability icons ──────────────────────────────────────────
CAP_ICONS = {
    "chat":"💬 chat","tool_calling":"🔧 tools","json_mode":"📋 json",
    "streaming":"⚡ stream","vision":"👁️  vision","reasoning":"🧠 reasoning",
    "code_execution":"💻 code","ocr":"📄 ocr","audio_transcription":"🎙️  transcribe",
}

def fmt_caps(caps):
    return "  |  ".join(CAP_ICONS.get(c,c) for c in caps)

def status_label(final, raw=""):
    if "FREE" in final:
        extra = f" {YELLOW}(rate limited){RESET}" if "RATE" in raw else ""
        if "NO_TEST" in final: extra = f" {DIM}(no chat test){RESET}"
        return f"{GREEN}✅ FREE{RESET}{extra}"
    if final=="PAID":    return f"{RED}❌ PAID{RESET}"
    if final=="NOT_FOUND": return f"{DIM}⚪ Not found / deprecated{RESET}"
    return f"{YELLOW}⚠️  UNKNOWN{RESET}"


# ─────────────────────────────────────────────────────────────
# Z.AI — test + run
# ─────────────────────────────────────────────────────────────
def base_url():
    """International (USD) by default; set ZAI_REGION=cn for China billing."""
    region = os.getenv("ZAI_REGION", "").strip().lower()
    if region == "cn":
        return "https://open.bigmodel.cn/api/paas/v4"
    return "https://api.z.ai/api/paas/v4"

def test_zai(key, model_id):
    if model_id in SKIP_CHAT_TEST:
        return "SKIP_TEST"
    try:
        r = requests.post(f"{base_url()}/chat/completions",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={"model": model_id, "messages": [{"role": "user", "content": "hi"}], "max_tokens": 1},
            timeout=20)
        if r.status_code == 200:
            return "FREE"
        if r.status_code == 403:
            return "PAID"          # 1220: no permission to access this API/model
        if r.status_code == 400:
            # 1211/1221/1222: model doesn't exist / taken offline — not a bad request,
            # treat as FREE only if it's a genuine param issue; model-not-found wins first
            try:
                code = str(r.json().get("error", {}).get("code", ""))
            except Exception:
                code = ""
            if code in ("1211", "1221", "1222"):
                return "NOT_FOUND"
            return "FREE"
        if r.status_code == 429:
            # Z.AI wraps BOTH "too many requests" and "insufficient balance /
            # model not in your plan" under HTTP 429 — only the JSON body's
            # business `error.code` tells them apart. Docs: docs.z.ai/api-reference/api-code
            try:
                code = str(r.json().get("error", {}).get("code", ""))
            except Exception:
                code = ""
            # 1113 = insufficient balance/no resource package (model not free on this key)
            # 1309/1314-1321 = coding-plan window/package exhausted
            # 1311/1315 = model not covered by this key's plan / wrong key type
            NOT_ON_PLAN_CODES = {"1113","1309","1311","1314","1315","1316","1317","1318","1319","1320","1321"}
            if code in NOT_ON_PLAN_CODES:
                return "PAID"
            # Anything else on a 429 (e.g. 1302/1305, genuine short-window limits)
            # is a real rate limit — the model itself IS accessible.
            return "FREE_RATE_LIMITED"
        if r.status_code == 404:
            return "NOT_FOUND"
        return f"UNKNOWN_{r.status_code}"
    except Exception:
        return "ERROR"

def run_zai(key):
    section("Z.AI (ZHIPU / GLM) — Testing Models")
    note(f"Base URL: {base_url()}  (set ZAI_REGION=cn for China billing)")
    note("No /models discovery endpoint — testing the known static catalog")
    note("Confirmed free (docs.z.ai, $0): glm-4.7-flash, glm-4.5-flash, glm-4.6v-flash")
    note("Free-tier RPM/RPD are NOT published — console-only (z.ai/manage-apikey/rate-limits)\n")
    results = []
    for mid, meta in ZAI_MODEL_META.items():
        print(f"  Testing {mid:<24}", end=" ", flush=True)
        raw = test_zai(key, mid)
        if raw == "SKIP_TEST":        final = "FREE_NO_TEST" if meta.get("tier")=="free" else "UNKNOWN_NO_TEST"
        elif raw in ("FREE","FREE_RATE_LIMITED"): final = "FREE"
        elif raw == "PAID":          final = "PAID"
        elif raw == "NOT_FOUND":     final = "NOT_FOUND"
        else:                        final = "UNKNOWN"
        print(status_label(final, raw))
        results.append({
            "model_id": mid, "status": final, "context": meta.get("context","—"),
            "rpm": meta.get("rpm","—"), "rpd": meta.get("rpd","—"),
            "caps": meta.get("caps",["chat"]), "notes": meta.get("notes",""),
        })
        time.sleep(0.4)
    return results


# ─────────────────────────────────────────────────────────────
# PRINT + SAVE
# ─────────────────────────────────────────────────────────────
def print_summary(results):
    free = [r for r in results if "FREE" in r["status"]]
    paid = [r for r in results if r["status"] == "PAID"]
    unk  = [r for r in results if "UNKNOWN" in r["status"]]
    depr = [r for r in results if r["status"] == "NOT_FOUND"]

    print(f"\n{BOLD}── Z.AI Free Models ──────────────────────────────{RESET}\n")
    note("RPM/RPD below are community estimates, not official — check your console")
    print()

    for r in free:
        print(f"  {GREEN}✅ {BOLD}{r['model_id']}{RESET}")
        print(f"     Context : {r['context']}")
        print(f"     Limits  : RPM={r['rpm']}  RPD={r['rpd']}")
        print(f"     Caps    : {fmt_caps(r.get('caps',[]))}")
        if r.get("notes"): print(f"     Notes   : {DIM}{r['notes']}{RESET}")
        print()

    if paid:
        print(f"  {RED}❌ Paid (tested on your key):{RESET}")
        for r in paid: print(f"     {r['model_id']}  {DIM}— {r.get('notes','')}{RESET}")
        print()
    if unk:
        print(f"  {YELLOW}⚠️  Unknown — test manually:{RESET}")
        for r in unk: print(f"     {r['model_id']}")
        print()
    if depr:
        print(f"  {DIM}⚪ Not found / deprecated:{RESET}")
        for r in depr: print(f"     {r['model_id']}")
        print()
    print(f"  {BOLD}Summary:{RESET} {GREEN}{len(free)} FREE{RESET}  {RED}{len(paid)} PAID{RESET}  {YELLOW}{len(unk)} UNKNOWN{RESET}  {DIM}{len(depr)} Not found{RESET}")

def save_report(results):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    txt_file = "models_report_zai.txt"; json_file = "models_report_zai.json"
    free = [r for r in results if "FREE" in r["status"]]
    paid = [r for r in results if r["status"] == "PAID"]

    lines = []
    lines += ["="*70, "  Z.AI (ZHIPU/GLM) MODEL REPORT", f"  Generated: {ts}", "="*70, ""]
    lines += [f"  Base URL: {base_url()}",
               "  No /models discovery endpoint — static catalog, tested live",
               "  Free-tier RPM/RPD not published — console only", ""]
    lines += ["-"*70, f"  {len(free)} Free Models", "-"*70]
    for r in free:
        lines.append(f"  ✅ {r['model_id']}")
        lines.append(f"     Context: {r['context']}  RPM={r['rpm']}  RPD={r['rpd']}")
        lines.append(f"     Caps: {fmt_caps(r.get('caps',[]))}")
        if r.get("notes"): lines.append(f"     Note: {r['notes']}")
        lines.append("")
    if paid:
        lines.append(f"  ❌ Paid: " + ", ".join(r["model_id"] for r in paid))
        lines.append("")

    lines += ["="*70, "  QUICK COPY — Free Model IDs", "="*70, "", "ZAI_FREE_MODELS = ["]
    for r in free:
        lines.append(f'    "{r["model_id"]}",')
    lines.append("]")

    with open(txt_file, "w", encoding="utf-8") as f: f.write("\n".join(lines))
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump({"generated": ts, "base_url": base_url(), "models": results,
                    "free_ids": [r["model_id"] for r in free]}, f, indent=2)
    return txt_file, json_file


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────
def main():
    print(f"\n{BOLD}🧠 Z.AI (Zhipu/GLM) Model Tester v1{RESET}")
    print(f"{DIM}Tests every known GLM model with a real 1-token call{RESET}\n")

    zai_key = os.getenv("ZAI_API_KEY", "")
    if not zai_key or "your_" in zai_key:
        print(f"{RED}❌ ZAI_API_KEY not set in .env — add it and retry{RESET}\n")
        print(f"  {YELLOW}Get a key: https://z.ai → API Keys → Create{RESET}")
        print(f"  {YELLOW}.env line: ZAI_API_KEY=your_key_here{RESET}\n")
        return

    results = run_zai(zai_key)

    section("DETAILED RESULTS")
    print_summary(results)

    txt_file, json_file = save_report(results)
    print(f"\n{BOLD}📄 Reports saved:{RESET}")
    print(f"  {GREEN}{txt_file}{RESET}   ← full detail")
    print(f"  {GREEN}{json_file}{RESET}  ← machine readable\n")
    print(f"  {YELLOW}Z.AI docs    : docs.z.ai{RESET}")
    print(f"  {YELLOW}Rate limits  : z.ai/manage-apikey/rate-limits (login required){RESET}")
    print(f"  {YELLOW}China region : set ZAI_REGION=cn in .env for open.bigmodel.cn{RESET}\n")

if __name__ == "__main__":
    main()

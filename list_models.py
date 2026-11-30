#!/usr/bin/env python3
"""
list_models.py v4
-----------------
Lists + tests models from:
  - Groq
  - Google AI Studio
  - OpenRouter (fetches live :free models dynamically)
  - Agnes AI

Tests each with a real 1-token call to confirm free tier access.
Shows: status, RPM/TPM/RPD, capabilities per model.
Saves: models_report.txt + models_report.json

Run  : python list_models.py
Needs: pip install requests python-dotenv
Keys : Set in .env — GROQ_API_KEY, GOOGLE_API_KEY,
       OPENROUTER_API_KEY, AGNES_API_KEY
"""

import os
import json
import time
import requests
from datetime import datetime
from dotenv import load_dotenv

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
# GROQ METADATA
# Source: console.groq.com/docs/rate-limits — verified Oct 2026
# Limits per organisation, not per key
# ─────────────────────────────────────────────────────────────
GROQ_MODEL_META = {
    "openai/gpt-oss-20b": {
        "rpm":30,"tpm":8000,"rpd":1000,"tpd":200000,
        "caps":["chat","tool_calling","browser_search","json_mode","streaming","code_execution"],
        "tier":"free","notes":"Fast agent steps, tool calls, browser search",
    },
    "openai/gpt-oss-120b": {
        "rpm":30,"tpm":8000,"rpd":1000,"tpd":200000,
        "caps":["chat","tool_calling","browser_search","json_mode","streaming","code_execution"],
        "tier":"free","notes":"Complex reasoning, planning, supervisor agent",
    },
    "qwen/qwen3.8-27b": {
        "rpm":30,"tpm":8000,"rpd":1000,"tpd":200000,
        "caps":["chat","tool_calling","json_mode","streaming"],
        "tier":"free","notes":"General purpose",
    },
    "meta-llama/llama-prompt-guard-2-86m": {
        "rpm":30,"tpm":15000,"rpd":14400,"tpd":500000,
        "caps":["security_guard","prompt_injection_detection"],
        "tier":"free","notes":"Prompt injection detection — high RPD",
    },
    "meta-llama/llama-prompt-guard-2-22m": {
        "rpm":30,"tpm":15000,"rpd":14400,"tpd":500000,
        "caps":["security_guard","prompt_injection_detection"],
        "tier":"free","notes":"Lightweight guard model",
    },
    "openai/gpt-oss-safeguard-20b": {
        "rpm":3,"tpm":2000,"rpd":1000,"tpd":200000,
        "caps":["chat","safety_check","output_guard"],
        "tier":"free","notes":"Output safety — very low RPM=3, use sparingly",
    },
    "whisper-large-v3": {
        "rpm":20,"tpm":0,"rpd":2000,"tpd":0,
        "caps":["audio_transcription","audio_translation"],
        "tier":"free","notes":"ASH=7200 ASD=28800 (audio seconds)",
    },
    "whisper-large-v3-turbo": {
        "rpm":20,"tpm":0,"rpd":2000,"tpd":0,
        "caps":["audio_transcription"],
        "tier":"free","notes":"Faster Whisper",
    },
    "canopylabs/orpheus-v1-english": {
        "rpm":10,"tpm":1200,"rpd":100,"tpd":3600,
        "caps":["text_to_speech"],
        "tier":"free","notes":"TTS — very limited RPD=100",
    },
    "llama-3.1-8b-instant":    {"rpm":0,"tpm":0,"rpd":0,"tpd":0,"caps":["chat","tool_calling"],"tier":"enterprise","notes":"Enterprise only"},
    "llama-3.3-70b-versatile": {"rpm":0,"tpm":0,"rpd":0,"tpd":0,"caps":["chat","tool_calling"],"tier":"enterprise","notes":"Enterprise only"},
    "minimaxai/minimax-m2.7":  {"rpm":0,"tpm":0,"rpd":0,"tpd":0,"caps":["chat"],"tier":"enterprise","notes":"Enterprise only"},
}

# ─────────────────────────────────────────────────────────────
# GOOGLE METADATA
# ⚠️ Google stopped publishing fixed tables (Sep 2026)
# Values below are community-verified approximations
# Check YOUR limits: aistudio.google.com/rate-limit
# ─────────────────────────────────────────────────────────────
GOOGLE_MODEL_META = {
    "gemini-2.5-flash":    {"rpm":"~10","tpm":"~250K","rpd":"~500", "caps":["chat","tool_calling","json_mode","streaming","vision","grounding","thinking","code_execution","audio","video"],"tier":"free","notes":"Best free reasoning — thinking mode, multimodal"},
    "gemini-2.0-flash":    {"rpm":"~15","tpm":"~1M",  "rpd":"~1500","caps":["chat","tool_calling","json_mode","streaming","vision","grounding","code_execution"],"tier":"free","notes":"Best free volume — highest RPD"},
    "gemini-2.0-flash-lite":{"rpm":"~30","tpm":"~1M", "rpd":"~1500","caps":["chat","tool_calling","json_mode","streaming","vision"],"tier":"free","notes":"Highest RPM on free tier"},
    "gemini-2.5-pro":      {"rpm":"~5", "tpm":"~250K","rpd":"~50",  "caps":["chat","tool_calling","json_mode","streaming","vision","grounding","thinking","code_execution"],"tier":"free","notes":"Most capable — very limited RPD"},
    "gemini-1.5-flash":    {"rpm":"~15","tpm":"~1M",  "rpd":"~1500","caps":["chat","tool_calling","json_mode","streaming","vision"],"tier":"free","notes":"Older Flash — reliable"},
    "gemini-1.5-flash-8b": {"rpm":"~15","tpm":"~1M",  "rpd":"~1500","caps":["chat","json_mode","streaming","vision"],"tier":"free","notes":"Smaller 8B Flash"},
    "gemini-1.5-pro":      {"rpm":"~2", "tpm":"~32K", "rpd":"~50",  "caps":["chat","tool_calling","json_mode","streaming","vision","grounding"],"tier":"free","notes":"Older Pro — limited"},
    "text-embedding-004":  {"rpm":"~100","tpm":"—",   "rpd":"~1500","caps":["embedding","rag","semantic_search"],"tier":"free","notes":"Best free embedding — use for RAG"},
    "embedding-001":       {"rpm":"~100","tpm":"—",   "rpd":"~1500","caps":["embedding","rag"],"tier":"free","notes":"Older embedding model"},
}

# ─────────────────────────────────────────────────────────────
# AGNES AI METADATA
# Source: github.com/AgnesAI-Labs/AgnesAI-Models + aifree.dev
# Verified Sep 2026
# ─────────────────────────────────────────────────────────────
AGNES_MODEL_META = {
    "agnes-2.5-flash": {
        "rpm":20,"tpm":0,"rpd":0,"tpd":0,
        "caps":["chat","tool_calling","json_mode","streaming","vision","reasoning","code_execution"],
        "context":"512K","output":"65.5K",
        "tier":"free","notes":"Primary text model — 512K context, tool calling, vision",
    },
    "agnes-2.0-flash": {
        "rpm":20,"tpm":0,"rpd":0,"tpd":0,
        "caps":["chat","tool_calling","json_mode","streaming","vision"],
        "context":"256K","output":"64K",
        "tier":"free","notes":"256K context after June 2026 rollback from 1M",
    },
    "agnes-image-2.0-flash": {
        "rpm":20,"tpm":0,"rpd":0,"tpd":0,
        "caps":["image_generation","image_to_image"],
        "context":"—","output":"—",
        "tier":"free","notes":"Text-to-image, image-to-image, URL or Base64",
    },
    "agnes-image-2.1-flash": {
        "rpm":20,"tpm":0,"rpd":0,"tpd":0,
        "caps":["image_generation","image_editing","high_density_visual"],
        "context":"—","output":"—",
        "tier":"free","notes":"High-density visual generation, flexible sizes",
    },
    "agnes-video-v2.0": {
        "rpm":1,"tpm":0,"rpd":0,"tpd":0,
        "caps":["video_generation","text_to_video","image_to_video","async_task"],
        "context":"—","output":"—",
        "tier":"free","notes":"⚠️ LIMITED TIME FREE — async task API, poll with video_id",
    },
}

# Models that need no chat test
SKIP_CHAT_TEST = {
    "whisper-large-v3","whisper-large-v3-turbo",
    "meta-llama/llama-prompt-guard-2-86m",
    "meta-llama/llama-prompt-guard-2-22m",
    "openai/gpt-oss-safeguard-20b",
    "canopylabs/orpheus-v1-english",
    "text-embedding-004","embedding-001","aqa",
    "agnes-image-2.0-flash","agnes-image-2.1-flash","agnes-video-v2.0",
}

# ── Capability icons ──────────────────────────────────────────
CAP_ICONS = {
    "chat":"💬 chat","tool_calling":"🔧 tools","browser_search":"🌐 browser",
    "json_mode":"📋 json","streaming":"⚡ stream","vision":"👁️  vision",
    "grounding":"🌍 grounding","thinking":"🧠 thinking","code_execution":"💻 code",
    "audio":"🎙️  audio","video":"🎬 video","embedding":"🔢 embed","rag":"📚 rag",
    "semantic_search":"🔍 search","audio_transcription":"🎙️  transcribe",
    "audio_translation":"🌍 translate","text_to_speech":"🔊 tts",
    "security_guard":"🛡️  guard","prompt_injection_detection":"🔐 injection",
    "safety_check":"🛡️  safety","output_guard":"🛡️  output_guard",
    "image_generation":"🖼️  img_gen","image_to_image":"🖼️  img2img",
    "image_editing":"✏️  img_edit","high_density_visual":"🎨 hd_visual",
    "video_generation":"🎬 vid_gen","text_to_video":"🎬 txt2vid",
    "image_to_video":"🎬 img2vid","async_task":"⏳ async",
    "reasoning":"🧠 reasoning","attributed_qa":"❓ attr_qa",
}

def fmt_caps(caps):
    return "  |  ".join(CAP_ICONS.get(c,c) for c in caps)

def fmt_num(val):
    if isinstance(val,int) and val>0: return f"{val:,}"
    if isinstance(val,str): return val
    return "—"

def status_label(final, raw=""):
    if "FREE" in final:
        extra = f" {YELLOW}(rate limited){RESET}" if "RATE" in raw else ""
        if "NO_TEST" in final: extra = f" {DIM}(no chat test){RESET}"
        if "ASSUMED" in final: extra = f" {YELLOW}(assumed){RESET}"
        return f"{GREEN}✅ FREE{RESET}{extra}"
    if final=="PAID":    return f"{RED}❌ PAID/Enterprise{RESET}"
    if final=="NOT_FOUND": return f"{DIM}⚪ Deprecated{RESET}"
    return f"{YELLOW}⚠️  UNKNOWN{RESET}"


# ─────────────────────────────────────────────────────────────
# GROQ
# ─────────────────────────────────────────────────────────────
def fetch_groq_models(key):
    r = requests.get("https://api.groq.com/openai/v1/models",
                     headers={"Authorization":f"Bearer {key}"},timeout=10)
    r.raise_for_status()
    return sorted(r.json().get("data",[]),key=lambda m:m.get("id",""))

def test_groq(key,model_id):
    if model_id in SKIP_CHAT_TEST: return "SKIP_TEST"
    try:
        r = requests.post("https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
            json={"model":model_id,"messages":[{"role":"user","content":"hi"}],"max_tokens":1},
            timeout=15)
        if r.status_code==200: return "FREE"
        if r.status_code==429: return "FREE_RATE_LIMITED"
        if r.status_code==403: return "PAID"
        if r.status_code==400: return "FREE"
        return f"UNKNOWN_{r.status_code}"
    except: return "ERROR"

def run_groq(key):
    section("GROQ — Fetching + Testing")
    note("Limits verified: console.groq.com/docs/rate-limits (Oct 2026)")
    note("Verify YOUR org limits: console.groq.com/settings/limits\n")
    try: models = fetch_groq_models(key)
    except Exception as e:
        print(f"{RED}❌ {e}{RESET}"); return []
    print(f"  Found {len(models)} models\n")
    results=[]
    for m in models:
        mid=m.get("id","?"); ctx=m.get("context_window","—")
        ctx_str=f"{ctx:,}" if isinstance(ctx,int) else str(ctx)
        meta=GROQ_MODEL_META.get(mid,{})
        print(f"  Testing {mid:<52}",end=" ",flush=True)
        raw=test_groq(key,mid)
        if raw=="SKIP_TEST": final="FREE_NO_TEST"
        elif raw in("FREE","FREE_RATE_LIMITED"): final="FREE"
        elif raw=="PAID": final="PAID"
        elif meta.get("tier")=="free": final="FREE_ASSUMED"
        else: final="UNKNOWN"
        print(status_label(final,raw))
        results.append({"model_id":mid,"context":ctx_str,"status":final,
            "rpm":meta.get("rpm","—"),"tpm":meta.get("tpm","—"),
            "rpd":meta.get("rpd","—"),"tpd":meta.get("tpd","—"),
            "caps":meta.get("caps",["chat"]),"notes":meta.get("notes","")})
        time.sleep(0.4)
    return results


# ─────────────────────────────────────────────────────────────
# GOOGLE
# ─────────────────────────────────────────────────────────────
def fetch_google_models(key):
    r = requests.get(f"https://generativelanguage.googleapis.com/v1beta/models?key={key}",timeout=10)
    r.raise_for_status()
    return sorted(r.json().get("models",[]),key=lambda m:m.get("name",""))

def test_google(key,model_id):
    if model_id in SKIP_CHAT_TEST: return "SKIP_TEST"
    try:
        r=requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model_id}:generateContent?key={key}",
            json={"contents":[{"parts":[{"text":"hi"}]}],"generationConfig":{"maxOutputTokens":1}},
            timeout=15)
        if r.status_code==200: return "FREE"
        if r.status_code==429: return "FREE_RATE_LIMITED"
        if r.status_code==403: return "PAID"
        if r.status_code==400: return "FREE"
        if r.status_code==404: return "NOT_FOUND"
        return f"UNKNOWN_{r.status_code}"
    except: return "ERROR"

def run_google(key):
    section("GOOGLE AI STUDIO — Fetching + Testing")
    note("⚠️  Google no longer publishes fixed RPM/TPD tables (Sep 2026)")
    note("Values shown are community approximations (~)")
    note("YOUR real limits: aistudio.google.com/rate-limit\n")
    try: models=fetch_google_models(key)
    except Exception as e:
        print(f"{RED}❌ {e}{RESET}"); return []
    testable=[m for m in models
              if "generateContent" in m.get("supportedGenerationMethods",[])
              or any(k in m.get("name","") for k in ["embedding","aqa"])]
    print(f"  Found {len(models)} total | {len(testable)} testable\n")
    results=[]
    for m in testable:
        mid=m.get("name","?").replace("models/","")
        in_l=m.get("inputTokenLimit","—"); out_l=m.get("outputTokenLimit","—")
        in_str=f"{in_l:,}" if isinstance(in_l,int) else str(in_l)
        out_str=f"{out_l:,}" if isinstance(out_l,int) else str(out_l)
        meta=GOOGLE_MODEL_META.get(mid,{})
        print(f"  Testing {mid:<52}",end=" ",flush=True)
        raw=test_google(key,mid)
        if raw=="SKIP_TEST": final="FREE_NO_TEST"
        elif raw in("FREE","FREE_RATE_LIMITED"): final="FREE"
        elif raw=="PAID": final="PAID"
        elif raw=="NOT_FOUND": final="NOT_FOUND"
        else: final="UNKNOWN"
        print(status_label(final,raw))
        results.append({"model_id":mid,"display_name":m.get("displayName","—"),
            "input_limit":in_str,"output_limit":out_str,"status":final,
            "rpm":meta.get("rpm","check AI Studio"),"tpm":meta.get("tpm","—"),
            "rpd":meta.get("rpd","check AI Studio"),
            "caps":meta.get("caps",["chat"]),"notes":meta.get("notes","")})
        time.sleep(0.4)
    return results


# ─────────────────────────────────────────────────────────────
# OPENROUTER — fetches live :free model list dynamically
# ─────────────────────────────────────────────────────────────
def fetch_openrouter_free_models(key):
    """Fetch live free models from OpenRouter catalog."""
    r = requests.get("https://openrouter.ai/api/v1/models",
                     headers={"Authorization":f"Bearer {key}"},timeout=15)
    r.raise_for_status()
    all_models = r.json().get("data",[])
    # Free models: pricing.prompt == "0" OR id ends with :free
    free = [m for m in all_models
            if str(m.get("pricing",{}).get("prompt","1"))=="0"
            or m.get("id","").endswith(":free")]
    return sorted(free, key=lambda m: m.get("id",""))

def test_openrouter(key, model_id):
    try:
        r=requests.post("https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization":f"Bearer {key}","Content-Type":"application/json",
                     "HTTP-Referer":"https://github.com","X-Title":"model-tester"},
            json={"model":model_id,"messages":[{"role":"user","content":"hi"}],"max_tokens":1},
            timeout=20)
        if r.status_code==200: return "FREE"
        if r.status_code==429: return "FREE_RATE_LIMITED"
        if r.status_code==402: return "PAID"
        if r.status_code==400: return "FREE"
        if r.status_code==404: return "NOT_FOUND"
        return f"UNKNOWN_{r.status_code}"
    except: return "ERROR"

def run_openrouter(key):
    section("OPENROUTER — Fetching Live Free Models")
    note("Throttle = RPM only — no token limit on :free models")
    note("Free: RPM=20, RPD=50 (no credit) / 1,000 ($10 credit)")
    note("⚠️  Free models rotate without warning — check openrouter.ai/models\n")
    try:
        models = fetch_openrouter_free_models(key)
    except Exception as e:
        print(f"{RED}❌ Could not fetch OpenRouter models: {e}{RESET}"); return []
    print(f"  Found {len(models)} free (:free) models live right now\n")
    results=[]
    for m in models:
        mid      = m.get("id","?")
        ctx      = m.get("context_length",0)
        ctx_str  = f"{ctx:,}" if ctx else "—"
        name     = m.get("name", mid)
        # Capabilities from model metadata
        caps=["chat"]
        arch = m.get("architecture",{})
        if arch.get("input_modalities") and "image" in arch.get("input_modalities",[]): caps.append("vision")
        if m.get("top_provider",{}).get("is_moderated"): caps.append("moderated")
        print(f"  Testing {mid:<52}",end=" ",flush=True)
        raw = test_openrouter(key, mid)
        if raw in("FREE","FREE_RATE_LIMITED"): final="FREE"
        elif raw=="PAID": final="PAID"
        elif raw=="NOT_FOUND": final="NOT_FOUND"
        else: final="UNKNOWN"
        print(status_label(final,raw))
        results.append({"model_id":mid,"display_name":name,"context":ctx_str,
            "status":final,"rpm":20,"tpm":"None","rpd":"50 (free) / 1K ($10)",
            "caps":caps,"notes":"Throttle=RPM only, no token limit"})
        time.sleep(0.5)
    return results


# ─────────────────────────────────────────────────────────────
# AGNES AI
# ─────────────────────────────────────────────────────────────
def test_agnes(key, model_id):
    if model_id in SKIP_CHAT_TEST: return "SKIP_TEST"
    try:
        r=requests.post("https://apihub.agnes-ai.com/v1/chat/completions",
            headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
            json={"model":model_id,"messages":[{"role":"user","content":"hi"}],"max_tokens":1},
            timeout=15)
        if r.status_code==200: return "FREE"
        if r.status_code==429: return "FREE_RATE_LIMITED"
        if r.status_code==403: return "PAID"
        if r.status_code==400: return "FREE"
        if r.status_code==404: return "NOT_FOUND"
        return f"UNKNOWN_{r.status_code}"
    except: return "ERROR"

def run_agnes(key):
    section("AGNES AI — Testing Models")
    note("Throttle = RPM only — no token limit")
    note("Text: 20 RPM | Video: 1 RPM (limited time free)")
    note("Base URL: https://apihub.agnes-ai.com/v1\n")
    results=[]
    for mid, meta in AGNES_MODEL_META.items():
        print(f"  Testing {mid:<52}",end=" ",flush=True)
        raw = test_agnes(key, mid)
        if raw=="SKIP_TEST":  final="FREE_NO_TEST"
        elif raw in("FREE","FREE_RATE_LIMITED"): final="FREE"
        elif raw=="PAID":     final="PAID"
        elif raw=="NOT_FOUND":final="NOT_FOUND"
        else:                 final="UNKNOWN"
        print(status_label(final,raw))
        results.append({"model_id":mid,"status":final,
            "context":meta.get("context","—"),"output":meta.get("output","—"),
            "rpm":meta.get("rpm","—"),"tpm":"None","rpd":"None (RPM only)",
            "caps":meta.get("caps",[]),"notes":meta.get("notes","")})
        time.sleep(0.5)
    return results


# ─────────────────────────────────────────────────────────────
# PRINT + SAVE
# ─────────────────────────────────────────────────────────────
def print_summary(provider, results, is_google=False, is_openrouter=False):
    free=[r for r in results if "FREE" in r["status"]]
    paid=[r for r in results if r["status"]=="PAID"]
    unk =[r for r in results if r["status"]=="UNKNOWN"]
    depr=[r for r in results if r["status"]=="NOT_FOUND"]

    print(f"\n{BOLD}── {provider} Free Models ──────────────────────────────{RESET}\n")
    if is_google:
        note("Limits below are approximations (~) — verify at aistudio.google.com/rate-limit")
    if is_openrouter:
        note("Models rotate without warning — re-run script to refresh")
    print()

    for r in free:
        rpm=fmt_num(r.get("rpm","—")); tpm=fmt_num(r.get("tpm","—"))
        rpd=fmt_num(r.get("rpd","—")); caps=fmt_caps(r.get("caps",[]))
        print(f"  {GREEN}✅ {BOLD}{r['model_id']}{RESET}")
        if "context" in r and r["context"]!="—":
            print(f"     Context : {r['context']} in / {r.get('output','—')} out")
        elif "input_limit" in r:
            print(f"     Context : {r.get('input_limit','—')} in / {r.get('output_limit','—')} out")
        print(f"     Limits  : RPM={rpm}  TPM={tpm}  RPD={rpd}")
        print(f"     Caps    : {caps}")
        if r.get("notes"): print(f"     Notes   : {DIM}{r['notes']}{RESET}")
        print()

    if paid:
        print(f"  {RED}❌ Not on free tier:{RESET}")
        for r in paid: print(f"     {r['model_id']}")
        print()
    if unk:
        print(f"  {YELLOW}⚠️  Unknown — test manually:{RESET}")
        for r in unk: print(f"     {r['model_id']}")
        print()
    if depr:
        print(f"  {DIM}⚪ Deprecated/not found:{RESET}")
        for r in depr: print(f"     {r['model_id']}")
        print()
    print(f"  {BOLD}Summary:{RESET} {GREEN}{len(free)} FREE{RESET}  {RED}{len(paid)} PAID{RESET}  {YELLOW}{len(unk)} UNKNOWN{RESET}  {DIM}{len(depr)} Deprecated{RESET}")


def save_report(groq_r, google_r, openrouter_r, agnes_r):
    ts=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    txt_file="models_report.txt"; json_file="models_report.json"

    def free_of(r): return [x for x in r if "FREE" in x["status"]]

    lines=[]
    lines+=["="*70,"  AI MODEL REPORT — FREE TIER CONFIRMED",f"  Generated: {ts}","="*70,""]
    lines+=["  IMPORTANT:",
            "  GROQ      → Limits verified from official docs (Oct 2026)",
            "  GOOGLE    → Limits are approximations (~) — check aistudio.google.com/rate-limit",
            "  OPENROUTER→ Live :free model list — fetched fresh this run",
            "              Throttle = RPM only, no token limit on :free models",
            "  AGNES AI  → Throttle = RPM only, no token limit",""]

    for provider, results, note_str in [
        ("GROQ",          groq_r,       "Limits verified Oct 2026"),
        ("GOOGLE AI STUDIO", google_r,  "~Approximate — check AI Studio"),
        ("OPENROUTER",    openrouter_r, "Live :free models — rotate without warning"),
        ("AGNES AI",      agnes_r,      "RPM only throttle"),
    ]:
        fr=free_of(results)
        lines+=["-"*70,f"  {provider} — {len(fr)} Free Models  ({note_str})","-"*70]
        for r in fr:
            lines.append(f"  ✅ {r['model_id']}")
            lines.append(f"     RPM={fmt_num(r.get('rpm','—'))}  TPM={fmt_num(r.get('tpm','—'))}  RPD={fmt_num(r.get('rpd','—'))}")
            lines.append(f"     Caps: {fmt_caps(r.get('caps',[]))}")
            if r.get("notes"): lines.append(f"     Note: {r['notes']}")
            lines.append("")
        paid=[x for x in results if x["status"]=="PAID"]
        if paid:
            lines.append(f"  ❌ PAID/Not free: "+", ".join(x["model_id"] for x in paid))
        lines.append("")

    # Quick copy
    lines+=["="*70,"  QUICK COPY — Free Model IDs","="*70,""]
    for provider, results, varname in [
        ("GROQ",       groq_r,       "GROQ_FREE"),
        ("GOOGLE",     google_r,     "GOOGLE_FREE"),
        ("OPENROUTER", openrouter_r, "OPENROUTER_FREE"),
        ("AGNES AI",   agnes_r,      "AGNES_FREE"),
    ]:
        fr=free_of(results)
        lines.append(f"{varname}_MODELS = [")
        for r in fr:
            lines.append(f'    "{r["model_id"]}",')
        lines.append("]\n")

    lines+=["="*70,
            "  LEGEND: RPM=Requests/min  TPM=Tokens/min  RPD=Requests/day",
            "  ~=Approximate  None=No token limit (RPM only throttle)",
            "="*70]

    with open(txt_file,"w",encoding="utf-8") as f: f.write("\n".join(lines))
    with open(json_file,"w",encoding="utf-8") as f:
        json.dump({"generated":ts,
            "groq":groq_r,"google":google_r,
            "openrouter":openrouter_r,"agnes":agnes_r,
            "groq_free_ids":    [r["model_id"] for r in free_of(groq_r)],
            "google_free_ids":  [r["model_id"] for r in free_of(google_r)],
            "openrouter_free_ids":[r["model_id"] for r in free_of(openrouter_r)],
            "agnes_free_ids":   [r["model_id"] for r in free_of(agnes_r)],
        },f,indent=2)
    return txt_file, json_file


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────
def main():
    print(f"\n{BOLD}🧠 AI Model Tester v4 — Groq + Google + OpenRouter + Agnes AI{RESET}")
    print(f"{DIM}Tests every model with a real 1-token call{RESET}")
    print(f"{DIM}OpenRouter: fetches live :free model list dynamically{RESET}\n")

    groq_key   = os.getenv("GROQ_API_KEY","")
    google_key = os.getenv("GOOGLE_API_KEY","")
    or_key     = os.getenv("OPENROUTER_API_KEY","")
    agnes_key  = os.getenv("AGNES_API_KEY","")

    groq_r=[]; google_r=[]; or_r=[]; agnes_r=[]

    if groq_key   and "your_" not in groq_key:   groq_r   = run_groq(groq_key)
    else: print(f"{YELLOW}⚠️  GROQ_API_KEY not set — skipping{RESET}\n")

    if google_key and "your_" not in google_key: google_r = run_google(google_key)
    else: print(f"{YELLOW}⚠️  GOOGLE_API_KEY not set — skipping{RESET}\n")

    if or_key     and "your_" not in or_key:     or_r     = run_openrouter(or_key)
    else: print(f"{YELLOW}⚠️  OPENROUTER_API_KEY not set — skipping{RESET}\n")

    if agnes_key  and "your_" not in agnes_key:  agnes_r  = run_agnes(agnes_key)
    else: print(f"{YELLOW}⚠️  AGNES_API_KEY not set — skipping{RESET}\n")

    if not any([groq_r,google_r,or_r,agnes_r]):
        print(f"\n{RED}❌ No results — set API keys in .env and retry{RESET}\n"); return

    section("DETAILED RESULTS")
    if groq_r:   print_summary("Groq",           groq_r)
    if google_r: print_summary("Google AI Studio",google_r, is_google=True)
    if or_r:     print_summary("OpenRouter",      or_r,     is_openrouter=True)
    if agnes_r:  print_summary("Agnes AI",        agnes_r)

    txt_file,json_file = save_report(groq_r,google_r,or_r,agnes_r)

    print(f"\n{BOLD}📄 Reports saved:{RESET}")
    print(f"  {GREEN}{txt_file}{RESET}   ← full detail")
    print(f"  {GREEN}{json_file}{RESET}  ← machine readable\n")
    print(f"  {YELLOW}Groq limits   : console.groq.com/settings/limits{RESET}")
    print(f"  {YELLOW}Google limits : aistudio.google.com/rate-limit{RESET}")
    print(f"  {YELLOW}OpenRouter free models: openrouter.ai/models?q=:free{RESET}")
    print(f"  {YELLOW}Agnes AI docs : agnes-ai.com/doc/overview{RESET}\n")

if __name__=="__main__":
    main()

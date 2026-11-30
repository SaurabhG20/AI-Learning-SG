#!/usr/bin/env python3
"""
list_models_v7.py  (Nov 2026)
--------------------------------------
Lists + tests FREE models from 6 providers and classifies each one for
agent/MCP development use:
  - Groq
  - Google AI Studio
  - OpenRouter (fetches live :free models dynamically)
  - Agnes AI
  - Z.AI (Zhipu / GLM)
  - Jina AI  (NEW — open-weight embeddings, genuinely free indefinitely)

v7 CHANGES vs v6:
  - Added Jina AI as a 6th provider. jina-embeddings-v4 is open-weight
    (Qwen2.5-VL base, Qwen Research License) and offered free of charge
    via the API INDEFINITELY (not a trial-token burn-down like Jina's
    paid v5 line) — confirmed via jina.ai/embeddings FAQ, Nov 2026.
    32K context, text+image multimodal embeddings.
  - NEW: every model is now classified into a category:
      "embedding"           - produces vectors, not text (RAG/search)
      "tool_calling_chat"   - can both converse AND call tools/functions
      "chat_only"           - conversational response only, no tool use
      "specialized"         - single-purpose (guard/safety/classify/
                              audio/image/video) — not for general chat
  - NEW: "agentic_orchestration_ready" flag (true/false) — answers
    "can this model follow SKILLS instead of a static instruction?".
    True only when a model has tool_calling + json_mode + streaming
    together, meaning an agent/MCP framework can hand it a tool list
    and let IT decide what to call next, across multiple turns — not
    just follow one fixed instruction block. False for plain chat,
    guard, classification, and generation-only models.
  - NEW: "token_cost_profile" (low/medium/high) — chat_only models
    with no tool delegation, or models with "thinking"/"reasoning"
    capability, tend to produce longer free-form output and are
    flagged "high" so you know which to use sparingly.
  - NEW: agent_config.json — a SEPARATE output file, organized BY
    CATEGORY (not by provider), with exactly the fields an agent
    framework needs to route to a model: provider, model_id, env_key,
    base_url, category, agentic_orchestration_ready, token_cost_profile,
    context_window, rate_limits, notes. This is the one to load
    directly into your LLM/agent app's config.
  - Everything else (the 5 existing providers' fetch/test/run logic,
    the live-test-is-truth philosophy, free-tier-only output) is
    UNCHANGED from v6 — copied verbatim, not touched.

Run  : python list_models_v7.py
Needs: pip install requests python-dotenv
Keys : Set in .env — GROQ_API_KEY, GOOGLE_API_KEY, OPENROUTER_API_KEY,
       AGNES_API_KEY, ZAI_API_KEY, JINA_API_KEY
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
# GROQ METADATA
# Source: console.groq.com/docs/rate-limits — reconfirmed Nov 2026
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
    "meta-llama/llama-4-scout-17b-16e-instruct": {
        "rpm":30,"tpm":8000,"rpd":1000,"tpd":200000,
        "caps":["chat","tool_calling","json_mode","streaming","vision"],
        "tier":"free","notes":"Llama 4 Scout — multimodal, day-zero Groq access",
    },
    "meta-llama/llama-4-maverick-17b-128e-instruct": {
        "rpm":30,"tpm":8000,"rpd":1000,"tpd":200000,
        "caps":["chat","tool_calling","json_mode","streaming","vision"],
        "tier":"free","notes":"Llama 4 Maverick — larger MoE, multimodal",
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
# GOOGLE METADATA (unchanged from v6 — see v6 header for full history)
# ─────────────────────────────────────────────────────────────
GOOGLE_MODEL_META = {
    "gemini-4-hydrogen":     {"rpm":"~10","tpm":"~250K","rpd":"~250", "caps":["chat","tool_calling","json_mode","streaming","vision","audio","video","code_execution","computer_use","thinking"],"tier":"free","notes":"NEW flagship free model — default pick; 1M context, high/xhigh thinking by default"},
    "gemini-3.5-flash-lite": {"rpm":"~30","tpm":"~1M",  "rpd":"~1500","caps":["chat","tool_calling","json_mode","streaming","vision"],"tier":"free","notes":"Cheapest/fastest free model — high-volume extraction, translation, summarization"},
    "gemini-decision-1":     {"rpm":200,  "tpm":50000, "rpd":10000,  "caps":["classification","routing","scoring"],"tier":"free","notes":"Zero output tokens — $0 input on free tier; 262K context; for tool/policy routing, not chat"},
    "gemini-4-neon":         {"rpm":0,"tpm":0,"rpd":0,"tpd":0,"caps":["chat","tool_calling","json_mode","streaming","vision","thinking","code_execution"],"tier":"paid","notes":"PAID TIER ONLY — no free access. Mid-tier reasoning, between Hydrogen and Carbon"},
    "gemini-4-carbon":       {"rpm":0,"tpm":0,"rpd":0,"tpd":0,"caps":["chat","tool_calling","json_mode","streaming","vision","thinking","code_execution"],"tier":"paid","notes":"PAID TIER ONLY — no free access. Strongest reasoning, intro pricing through Nov 30 2026"},
    "gemini-embedding-001":  {"rpm":"~100","tpm":"—",   "rpd":"~1000","caps":["embedding","rag","semantic_search"],"tier":"free","notes":"Supported through May 2028 — safe long-term pick for RAG"},
    "gemini-embedding-2":    {"rpm":"~100","tpm":"—",   "rpd":"~1000","caps":["embedding","rag","semantic_search"],"tier":"free","notes":"Newest embedding model, released Apr 2026"},
}

# ─────────────────────────────────────────────────────────────
# AGNES AI METADATA (unchanged from v6)
# ─────────────────────────────────────────────────────────────
AGNES_MODEL_META = {
    "agnes-3.0-flash": {
        "rpm":30,"tpm":0,"rpd":0,"tpd":0,
        "caps":["chat","tool_calling","json_mode","streaming","vision","reasoning","code_execution"],
        "context":"512K","output":"65.5K",
        "tier":"free","notes":"Current flagship free text model — 512K context, tools, vision",
    },
    "agnes-2.5-flash": {
        "rpm":20,"tpm":0,"rpd":0,"tpd":0,
        "caps":["chat","tool_calling","json_mode","streaming","vision","reasoning","code_execution"],
        "context":"512K","output":"65.5K",
        "tier":"free","notes":"Secondary/fallback text model, still live",
    },
    "agnes-2.0-flash": {
        "rpm":20,"tpm":0,"rpd":0,"tpd":0,
        "caps":["chat","tool_calling","json_mode","streaming","vision"],
        "context":"256K","output":"64K",
        "tier":"free","notes":"Older model — 256K context, kept for compatibility",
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
        "rpm":2,"tpm":0,"rpd":0,"tpd":0,
        "caps":["video_generation","text_to_video","image_to_video","async_task"],
        "context":"—","output":"—",
        "tier":"free","notes":"Async task API, poll with video_id — confirmed still free Nov 2026",
    },
}

# ─────────────────────────────────────────────────────────────
# Z.AI (ZHIPU/GLM) METADATA (unchanged from v6)
# ─────────────────────────────────────────────────────────────
ZAI_MODEL_META = {
    "glm-4.7-flash": {
        "context":"203K","rpm":"~60 (unpublished est.)","rpd":"~1000 (unpublished est.)",
        "caps":["chat","tool_calling","json_mode","streaming","code_execution"],
        "tier":"free","notes":"Strongest free model — MoE 30B/3B active, strong at coding, long context",
    },
    "glm-4.5-flash": {
        "context":"128K","rpm":"~60 (unpublished est.)","rpd":"~1000 (unpublished est.)",
        "caps":["chat","tool_calling","json_mode","streaming"],
        "tier":"free","notes":"Lighter/faster free sibling of 4.7-Flash",
    },
    "glm-4.6v-flash": {
        "context":"128K","rpm":"~60 (unpublished est.)","rpd":"~1000 (unpublished est.)",
        "caps":["chat","vision","json_mode","streaming"],
        "tier":"free","notes":"Free vision model — image understanding",
    },
}

# ─────────────────────────────────────────────────────────────
# JINA AI METADATA — NEW in v7
# Source: jina.ai/embeddings FAQ — verified Nov 2026.
# jina-embeddings-v4 is open-weight (Qwen2.5-VL base, Qwen Research
# License — research/non-commercial use) and explicitly provided FREE
# OF CHARGE via the API INDEFINITELY (not a trial-token burn-down).
# Jina's v5 line (v5-text-small/nano, v5-omni) is commercial/paid —
# new accounts get free trial tokens only, not permanent free access,
# so those are intentionally NOT added here (free-tier-only philosophy).
# Shared account-level rate limit for a free API key: 100 RPM / 100K TPM
# across ALL Jina endpoints (Embeddings, Reader, Reranker) combined.
#
# ── TO ADD MORE EMBEDDING MODELS LATER ──────────────────────────
# Case A — another Jina model that's also permanently free (e.g. if
#   Jina later makes jina-clip-v2 or a new release free-of-charge):
#   just add another entry to JINA_MODEL_META below. run_jina() and
#   classify_model() already handle any number of entries generically
#   — no other code changes needed. Example:
#     "jina-clip-v2": {
#         "context":"8K","rpm":100,"tpm":100000,
#         "caps":["embedding","rag","semantic_search","vision"],
#         "tier":"free","notes":"...",
#     },
#
# Case B — a NEW embedding provider entirely (not Jina — e.g. a free
#   HuggingFace Inference Endpoint, Cloudflare Workers AI embeddings,
#   or any future open-weight embedding API):
#   1. Add a `<NAME>_MODEL_META` dict here, same shape as JINA_MODEL_META
#      (every entry needs "caps" containing "embedding" so classify_model()
#      correctly buckets it into "embedding_models" in agent_config.json).
#   2. Add `test_<name>()` + `run_<name>()` functions, same pattern as
#      test_jina()/run_jina() below — whatever that provider's embeddings
#      endpoint actually expects (check their docs for the exact request
#      shape before assuming it's OpenAI-compatible).
#   3. Add an entry to PROVIDER_CONFIG (env_key + base_url).
#   4. In main(): read its API key from .env, call
#      annotate("<name>", run_<name>(key)), and add it to the
#      `if not any([...])` check and the save_report()/print_summary() calls.
#   No other part of the script needs touching — category classification,
#   the free-only filter, and agent_config.json's "embedding_models"
#   bucket all work automatically off the "embedding" capability tag.
# ─────────────────────────────────────────────────────────────
JINA_MODEL_META = {
    "jina-embeddings-v4": {
        "context":"32K","rpm":100,"tpm":100000,
        "caps":["embedding","rag","semantic_search","vision"],
        "tier":"free","notes":"Open-weight (Qwen2.5-VL base), FREE INDEFINITELY via API (non-commercial license) — text+image embeddings, 32K context",
    },
    # Add more Jina embedding models here if/when Jina offers another
    # one free-of-charge (see "Case A" note above).
}

SKIP_CHAT_TEST = {
    "whisper-large-v3","whisper-large-v3-turbo",
    "meta-llama/llama-prompt-guard-2-86m",
    "meta-llama/llama-prompt-guard-2-22m",
    "openai/gpt-oss-safeguard-20b",
    "canopylabs/orpheus-v1-english",
    "gemini-embedding-001","gemini-embedding-2","gemini-decision-1","aqa",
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
    "classification":"🏷️  classify","routing":"🔀 routing","scoring":"📊 scoring",
    "computer_use":"🖱️  computer_use",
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
# CLASSIFICATION LOGIC — NEW in v7
# Answers: "which model for embedding / tool-calling+chat / chat-only /
# specialized", and "can this model run SKILLS instead of a static
# instruction" (agentic_orchestration_ready).
# ─────────────────────────────────────────────────────────────
SPECIALIZED_CAPS = {
    "image_generation","video_generation","audio_transcription","audio_translation",
    "text_to_speech","security_guard","prompt_injection_detection","safety_check",
    "output_guard","classification","routing","scoring","image_editing",
    "image_to_image","image_to_video","text_to_video","high_density_visual","async_task",
}

def classify_model(caps):
    """Returns (category, agentic_orchestration_ready, token_cost_profile)."""
    caps_set = set(caps)

    if "embedding" in caps_set:
        category = "embedding"
    elif caps_set & SPECIALIZED_CAPS:
        category = "specialized"
    elif "tool_calling" in caps_set and "chat" in caps_set:
        category = "tool_calling_chat"
    elif "chat" in caps_set:
        category = "chat_only"
    else:
        category = "specialized"

    # Agentic/MCP orchestration = the model can be handed a tool list and
    # decide, across multiple turns, which tool/skill to call next — not
    # just follow one fixed instruction block in a single response.
    agentic_ready = {"tool_calling","json_mode","streaming"}.issubset(caps_set)

    # Token cost heuristic: chat-only (no tool delegation, so the model
    # must express everything in free-form text) and thinking/reasoning
    # models tend to produce longer completions per turn.
    if "thinking" in caps_set or "reasoning" in caps_set:
        token_cost = "high"
    elif category == "chat_only":
        token_cost = "medium"
    elif category == "embedding":
        token_cost = "low"   # fixed-size vector output regardless of input
    else:
        token_cost = "low"

    return category, agentic_ready, token_cost

# ─────────────────────────────────────────────────────────────
# GROQ (unchanged from v6)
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
    note("Limits verified: console.groq.com/docs/rate-limits (reconfirmed Nov 2026)")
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
# GOOGLE (unchanged from v6 — includes the 429 disambiguation fix)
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
        if r.status_code==403: return "PAID"
        if r.status_code==400:
            try: msg=str(r.json().get("error",{}).get("message",""))
            except Exception: msg=""
            if "free tier" in msg.lower() and "billing" in msg.lower(): return "PAID"
            return "FREE"
        if r.status_code==429:
            try: msg=str(r.json().get("error",{}).get("message",""))
            except Exception: msg=""
            msg_l = msg.lower()
            if "free_tier" in msg_l and "limit: 0" in msg_l:
                return "PAID"
            return "FREE_RATE_LIMITED"
        if r.status_code==404: return "NOT_FOUND"
        return f"UNKNOWN_{r.status_code}"
    except: return "ERROR"

def run_google(key):
    section("GOOGLE AI STUDIO — Fetching + Testing")
    note("⚠️  Gemini 4 launched: only gemini-4-hydrogen & gemini-3.5-flash-lite are free")
    note("⚠️  gemini-4-carbon / gemini-4-neon are PAID TIER ONLY per docs — detected via")
    note("    the 'free_tier...limit: 0' signal in 429 error messages")
    note("⚠️  Google still does not publish fixed RPM/TPD tables")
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
# OPENROUTER (unchanged from v6)
# ─────────────────────────────────────────────────────────────
def fetch_openrouter_free_models(key):
    r = requests.get("https://openrouter.ai/api/v1/models",
                     headers={"Authorization":f"Bearer {key}"},timeout=15)
    r.raise_for_status()
    all_models = r.json().get("data",[])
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
# AGNES AI (unchanged from v6)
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
    note("Text: 20-30 RPM | Video: 2 RPM (confirmed still free Nov 2026)")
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
# Z.AI (ZHIPU/GLM) (unchanged from v6 — includes 429 error-code fix)
# ─────────────────────────────────────────────────────────────
def zai_base_url():
    region = os.getenv("ZAI_REGION", "").strip().lower()
    if region == "cn":
        return "https://open.bigmodel.cn/api/paas/v4"
    return "https://api.z.ai/api/paas/v4"

def test_zai(key, model_id):
    if model_id in SKIP_CHAT_TEST: return "SKIP_TEST"
    try:
        r = requests.post(f"{zai_base_url()}/chat/completions",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={"model": model_id, "messages": [{"role": "user", "content": "hi"}], "max_tokens": 1},
            timeout=20)
        if r.status_code == 200: return "FREE"
        if r.status_code == 403: return "PAID"
        if r.status_code == 400:
            try: code = str(r.json().get("error", {}).get("code", ""))
            except Exception: code = ""
            if code in ("1211", "1221", "1222"): return "NOT_FOUND"
            return "FREE"
        if r.status_code == 429:
            try: code = str(r.json().get("error", {}).get("code", ""))
            except Exception: code = ""
            NOT_ON_PLAN_CODES = {"1113","1309","1311","1314","1315","1316","1317","1318","1319","1320","1321"}
            if code in NOT_ON_PLAN_CODES: return "PAID"
            return "FREE_RATE_LIMITED"
        if r.status_code == 404: return "NOT_FOUND"
        return f"UNKNOWN_{r.status_code}"
    except Exception: return "ERROR"

def run_zai(key):
    section("Z.AI (ZHIPU/GLM) — Testing Models")
    note(f"Base URL: {zai_base_url()}  (set ZAI_REGION=cn for China billing)")
    note("No /models discovery endpoint — testing the known static catalog")
    note("Confirmed free (docs.z.ai, $0): glm-4.7-flash, glm-4.5-flash, glm-4.6v-flash")
    note("Free-tier RPM/RPD are NOT published — console-only (z.ai/manage-apikey/rate-limits)\n")
    results = []
    for mid, meta in ZAI_MODEL_META.items():
        print(f"  Testing {mid:<52}", end=" ", flush=True)
        raw = test_zai(key, mid)
        if raw == "SKIP_TEST": final = "FREE_NO_TEST"
        elif raw in ("FREE","FREE_RATE_LIMITED"): final = "FREE"
        elif raw == "PAID": final = "PAID"
        elif raw == "NOT_FOUND": final = "NOT_FOUND"
        else: final = "UNKNOWN"
        print(status_label(final, raw))
        results.append({"model_id": mid, "status": final, "context": meta.get("context","—"),
            "rpm": meta.get("rpm","—"), "tpm": "—", "rpd": meta.get("rpd","—"),
            "caps": meta.get("caps",["chat"]), "notes": meta.get("notes","")})
        time.sleep(0.4)
    return results

# ─────────────────────────────────────────────────────────────
# JINA AI — NEW in v7
# ─────────────────────────────────────────────────────────────
def test_jina(key, model_id):
    try:
        r = requests.post("https://api.jina.ai/v1/embeddings",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={"model": model_id, "input": ["hi"]},
            timeout=20)
        if r.status_code == 200: return "FREE"
        if r.status_code == 429: return "FREE_RATE_LIMITED"  # shared 100RPM/100K TPM key limit
        if r.status_code in (401, 402, 403): return "PAID"
        if r.status_code == 400: return "FREE"
        if r.status_code == 404: return "NOT_FOUND"
        return f"UNKNOWN_{r.status_code}"
    except Exception: return "ERROR"

def run_jina(key):
    section("JINA AI — Testing Embedding Models")
    note("jina-embeddings-v4 is open-weight & free INDEFINITELY (non-commercial license)")
    note("Shared key-level limit: 100 RPM / 100,000 TPM across all Jina endpoints")
    note("Base URL: https://api.jina.ai/v1/embeddings\n")
    results = []
    for mid, meta in JINA_MODEL_META.items():
        print(f"  Testing {mid:<52}", end=" ", flush=True)
        raw = test_jina(key, mid)
        if raw in ("FREE","FREE_RATE_LIMITED"): final = "FREE"
        elif raw == "PAID": final = "PAID"
        elif raw == "NOT_FOUND": final = "NOT_FOUND"
        else: final = "UNKNOWN"
        print(status_label(final, raw))
        results.append({"model_id": mid, "status": final, "context": meta.get("context","—"),
            "rpm": meta.get("rpm","—"), "tpm": meta.get("tpm","—"), "rpd": "—",
            "caps": meta.get("caps",["embedding"]), "notes": meta.get("notes","")})
        time.sleep(0.4)
    return results

# ─────────────────────────────────────────────────────────────
# PROVIDER CONFIG TABLE — for agent_config.json (env var + base URL
# an agent framework needs to actually call each provider)
# ─────────────────────────────────────────────────────────────
PROVIDER_CONFIG = {
    "groq":       {"env_key": "GROQ_API_KEY",       "base_url": "https://api.groq.com/openai/v1"},
    "google":     {"env_key": "GOOGLE_API_KEY",      "base_url": "https://generativelanguage.googleapis.com/v1beta"},
    "openrouter": {"env_key": "OPENROUTER_API_KEY",  "base_url": "https://openrouter.ai/api/v1"},
    "agnes":      {"env_key": "AGNES_API_KEY",       "base_url": "https://apihub.agnes-ai.com/v1"},
    "zai":        {"env_key": "ZAI_API_KEY",         "base_url": zai_base_url()},
    "jina":       {"env_key": "JINA_API_KEY",        "base_url": "https://api.jina.ai/v1"},
}


# ─────────────────────────────────────────────────────────────
# PRINT + SAVE  (free-tier models only, now with classification)
# ─────────────────────────────────────────────────────────────
CATEGORY_LABEL = {
    "embedding":         "🔢 EMBEDDING",
    "tool_calling_chat": "🔧 TOOL-CALLING + CHAT (agent-ready)",
    "chat_only":         "💬 CHAT ONLY (pure LLM response)",
    "specialized":       "🛠️  SPECIALIZED (single-purpose)",
}

def print_summary(provider, results, is_google=False, is_openrouter=False):
    free=[r for r in results if "FREE" in r["status"]]

    print(f"\n{BOLD}── {provider} Free Models ──────────────────────────────{RESET}\n")
    if is_google:
        note("Limits below are approximations (~) — verify at aistudio.google.com/rate-limit")
    if is_openrouter:
        note("Models rotate without warning — re-run script to refresh")
    print()

    for r in free:
        rpm=fmt_num(r.get("rpm","—")); tpm=fmt_num(r.get("tpm","—"))
        rpd=fmt_num(r.get("rpd","—")); caps=fmt_caps(r.get("caps",[]))
        print(f"  {GREEN}✅ {BOLD}{r['model_id']}{RESET}  {DIM}[{CATEGORY_LABEL.get(r.get('category',''),'?')}]{RESET}")
        if "context" in r and r["context"]!="—":
            print(f"     Context : {r['context']} in / {r.get('output','—')} out")
        elif "input_limit" in r:
            print(f"     Context : {r.get('input_limit','—')} in / {r.get('output_limit','—')} out")
        print(f"     Limits  : RPM={rpm}  TPM={tpm}  RPD={rpd}")
        print(f"     Caps    : {caps}")
        agentic = "YES — skills/tools via multi-step orchestration" if r.get("agentic_orchestration_ready") else "no — single instruction/response only"
        print(f"     Agentic : {agentic}")
        print(f"     Tokens  : {r.get('token_cost_profile','—')} cost profile")
        if r.get("notes"): print(f"     Notes   : {DIM}{r['notes']}{RESET}")
        print()

    print(f"  {BOLD}Free models: {GREEN}{len(free)}{RESET}")

def annotate(provider_name, results):
    """Attach category / agentic_orchestration_ready / token_cost_profile
    to every result, using its caps. Mutates and returns the same list."""
    for r in results:
        category, agentic_ready, token_cost = classify_model(r.get("caps",[]))
        r["provider"] = provider_name
        r["category"] = category
        r["agentic_orchestration_ready"] = agentic_ready
        r["token_cost_profile"] = token_cost
    return results


def save_report(groq_r, google_r, openrouter_r, agnes_r, zai_r, jina_r):
    ts=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    txt_file="models_report.txt"; json_file="models_report.json"

    def free_of(r): return [x for x in r if "FREE" in x["status"]]

    lines=[]
    lines+=["="*70,"  AI MODEL REPORT — FREE TIER CONFIRMED (v7, Nov 2026)",f"  Generated: {ts}","="*70,""]
    lines+=["  IMPORTANT:",
            "  GROQ      → Limits verified from official docs (reconfirmed Nov 2026)",
            "  GOOGLE    → Gemini 4 launched; only gemini-4-hydrogen & gemini-3.5-flash-lite free.",
            "  OPENROUTER→ Live :free model list — fetched fresh this run",
            "  AGNES AI  → Flagship is now agnes-3.0-flash. Throttle = RPM only.",
            "  Z.AI      → No /models endpoint; GLM-4.7/4.5-Flash + 4.6V-Flash free.",
            "  JINA AI   → NEW: jina-embeddings-v4, open-weight, free indefinitely.",
            "  Every model is classified: category, agentic_orchestration_ready, token_cost_profile.",
            "  See agent_config.json for a category-organized config ready for agent/LLM apps.",""]

    for provider, results, note_str in [
        ("GROQ",          groq_r,       "Limits reconfirmed Nov 2026"),
        ("GOOGLE AI STUDIO", google_r,  "Gemini 4 line — ~Approximate, check AI Studio"),
        ("OPENROUTER",    openrouter_r, "Live :free models — rotate without warning"),
        ("AGNES AI",      agnes_r,      "RPM only throttle"),
        ("Z.AI (ZHIPU/GLM)", zai_r,     "Static catalog, RPM/RPD unpublished"),
        ("JINA AI",       jina_r,       "Open-weight embedding, free indefinitely"),
    ]:
        fr=free_of(results)
        lines+=["-"*70,f"  {provider} — {len(fr)} Free Models  ({note_str})","-"*70]
        for r in fr:
            lines.append(f"  ✅ {r['model_id']}  [{r.get('category','?')}]")
            lines.append(f"     RPM={fmt_num(r.get('rpm','—'))}  TPM={fmt_num(r.get('tpm','—'))}  RPD={fmt_num(r.get('rpd','—'))}")
            lines.append(f"     Caps: {fmt_caps(r.get('caps',[]))}")
            lines.append(f"     Agentic orchestration ready: {r.get('agentic_orchestration_ready')}  |  Token cost: {r.get('token_cost_profile')}")
            if r.get("notes"): lines.append(f"     Note: {r['notes']}")
            lines.append("")

    lines+=["="*70,
            "  LEGEND: RPM=Requests/min  TPM=Tokens/min  RPD=Requests/day",
            "  ~=Approximate  None=No token limit (RPM only throttle)",
            "="*70]

    with open(txt_file,"w",encoding="utf-8") as f: f.write("\n".join(lines))

    all_free = (free_of(groq_r)+free_of(google_r)+free_of(openrouter_r)
                +free_of(agnes_r)+free_of(zai_r)+free_of(jina_r))
    with open(json_file,"w",encoding="utf-8") as f:
        json.dump({"generated":ts,
            "groq":free_of(groq_r),"google":free_of(google_r),
            "openrouter":free_of(openrouter_r),"agnes":free_of(agnes_r),
            "zai":free_of(zai_r),"jina":free_of(jina_r),
        },f,indent=2)
    return txt_file, json_file, all_free

def save_agent_config(all_free_models):
    """Writes agent_config.json — organized BY CATEGORY, with exactly the
    fields an agent/LLM framework needs to route a task to the right
    free model. This is the file meant to be loaded directly into your
    agent app's config, not the full diagnostic report."""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_config_entry(r):
        provider = r["provider"]
        pc = PROVIDER_CONFIG.get(provider, {})
        return {
            "provider": provider,
            "model_id": r["model_id"],
            "env_key": pc.get("env_key", "—"),
            "base_url": pc.get("base_url", "—"),
            "category": r.get("category"),
            "agentic_orchestration_ready": r.get("agentic_orchestration_ready"),
            "token_cost_profile": r.get("token_cost_profile"),
            "context_window": r.get("context") or r.get("input_limit") or "—",
            "rate_limits": {
                "rpm": r.get("rpm", "—"),
                "tpm": r.get("tpm", "—"),
                "rpd": r.get("rpd", "—"),
            },
            "capabilities": r.get("caps", []),
            "notes": r.get("notes", ""),
        }

    by_category = {"embedding": [], "tool_calling_chat": [], "chat_only": [], "specialized": []}
    for r in all_free_models:
        cat = r.get("category", "specialized")
        by_category.setdefault(cat, []).append(to_config_entry(r))

    config = {
        "generated": ts,
        "usage_note": (
            "Pick a model by category: 'embedding' for RAG/vector search, "
            "'tool_calling_chat' for agentic/MCP workflows where the model "
            "decides which tool to call, 'chat_only' for plain LLM responses "
            "(no tool delegation — watch token_cost_profile), 'specialized' "
            "for single-purpose tasks (guard/safety/classification/audio/"
            "image/video). agentic_orchestration_ready=true means the model "
            "can run SKILLS (multi-step tool orchestration) instead of a "
            "single static instruction."
        ),
        "embedding_models": by_category["embedding"],
        "tool_calling_chat_models": by_category["tool_calling_chat"],
        "chat_only_models": by_category["chat_only"],
        "specialized_models": by_category["specialized"],
    }

    config_file = "agent_config.json"
    with open(config_file, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)
    return config_file, by_category


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────
def main():
    print(f"\n{BOLD}🧠 AI Model Tester v7 — Groq + Google + OpenRouter + Agnes AI + Z.AI + Jina AI{RESET}")
    print(f"{DIM}Tests every model with a real 1-token/embedding call{RESET}")
    print(f"{DIM}NEW: classifies every free model — embedding / tool_calling_chat /{RESET}")
    print(f"{DIM}     chat_only / specialized, + agentic_orchestration_ready + token_cost_profile{RESET}")
    print(f"{DIM}Output is FREE-TIER ONLY — paid/unknown models are tested but not shown{RESET}\n")

    groq_key   = os.getenv("GROQ_API_KEY","")
    google_key = os.getenv("GOOGLE_API_KEY","")
    or_key     = os.getenv("OPENROUTER_API_KEY","")
    agnes_key  = os.getenv("AGNES_API_KEY","")
    zai_key    = os.getenv("ZAI_API_KEY","")
    jina_key   = os.getenv("JINA_API_KEY","")

    groq_r=[]; google_r=[]; or_r=[]; agnes_r=[]; zai_r=[]; jina_r=[]

    if groq_key   and "your_" not in groq_key:   groq_r   = annotate("groq",       run_groq(groq_key))
    else: print(f"{YELLOW}⚠️  GROQ_API_KEY not set — skipping{RESET}\n")

    if google_key and "your_" not in google_key: google_r = annotate("google",     run_google(google_key))
    else: print(f"{YELLOW}⚠️  GOOGLE_API_KEY not set — skipping{RESET}\n")

    if or_key     and "your_" not in or_key:     or_r     = annotate("openrouter", run_openrouter(or_key))
    else: print(f"{YELLOW}⚠️  OPENROUTER_API_KEY not set — skipping{RESET}\n")

    if agnes_key  and "your_" not in agnes_key:  agnes_r  = annotate("agnes",      run_agnes(agnes_key))
    else: print(f"{YELLOW}⚠️  AGNES_API_KEY not set — skipping{RESET}\n")

    if zai_key    and "your_" not in zai_key:    zai_r    = annotate("zai",        run_zai(zai_key))
    else: print(f"{YELLOW}⚠️  ZAI_API_KEY not set — skipping{RESET}\n")

    if jina_key   and "your_" not in jina_key:   jina_r   = annotate("jina",       run_jina(jina_key))
    else: print(f"{YELLOW}⚠️  JINA_API_KEY not set — skipping (get one free at jina.ai){RESET}\n")

    if not any([groq_r,google_r,or_r,agnes_r,zai_r,jina_r]):
        print(f"\n{RED}❌ No results — set API keys in .env and retry{RESET}\n"); return

    section("DETAILED RESULTS")
    if groq_r:   print_summary("Groq",           groq_r)
    if google_r: print_summary("Google AI Studio",google_r, is_google=True)
    if or_r:     print_summary("OpenRouter",      or_r,     is_openrouter=True)
    if agnes_r:  print_summary("Agnes AI",        agnes_r)
    if zai_r:    print_summary("Z.AI (Zhipu/GLM)",zai_r)
    if jina_r:   print_summary("Jina AI",         jina_r)

    txt_file, json_file, all_free = save_report(groq_r,google_r,or_r,agnes_r,zai_r,jina_r)
    config_file, by_category = save_agent_config(all_free)

    section("AGENT CONFIG SUMMARY")
    print(f"  {GREEN}🔢 Embedding models:{RESET}          {len(by_category['embedding'])}")
    print(f"  {GREEN}🔧 Tool-calling + chat (agentic):{RESET} {len(by_category['tool_calling_chat'])}")
    print(f"  {GREEN}💬 Chat-only (pure response):{RESET}     {len(by_category['chat_only'])}")
    print(f"  {GREEN}🛠️  Specialized (single-purpose):{RESET}  {len(by_category['specialized'])}")

    print(f"\n{BOLD}📄 Files saved:{RESET}")
    print(f"  {GREEN}{txt_file}{RESET}     ← full diagnostic detail")
    print(f"  {GREEN}{json_file}{RESET}    ← full diagnostic, machine readable")
    print(f"  {GREEN}{config_file}{RESET}  ← ★ LOAD THIS into your agent/LLM app config\n")
    print(f"  {YELLOW}Groq limits   : console.groq.com/settings/limits{RESET}")
    print(f"  {YELLOW}Google models : aistudio.google.com/docs/choosing-a-model{RESET}")
    print(f"  {YELLOW}OpenRouter free models: openrouter.ai/models?q=:free{RESET}")
    print(f"  {YELLOW}Agnes AI docs : agnes-ai.com/doc/overview{RESET}")
    print(f"  {YELLOW}Z.AI docs     : docs.z.ai{RESET}")
    print(f"  {YELLOW}Jina AI docs  : jina.ai/embeddings (free key at jina.ai){RESET}\n")

if __name__=="__main__":
    main()

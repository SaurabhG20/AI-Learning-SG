# list_models_v7.py — Update Guide

A quick reference for future-you (or Claude) before touching this script again.
Covers: what v7 actually does, how it's structured, and the exact steps for
common updates. Read this before asking for changes — it'll save a round trip.

## What this script is for

Tests **free-tier models** across 6 providers (Groq, Google AI Studio,
OpenRouter, Agnes AI, Z.AI, Jina AI) with real API calls, classifies each
confirmed-free model for agent/MCP development use, and writes two files:

- `models_report.txt` / `models_report.json` — full diagnostic detail, all providers
- **`agent_config.json`** — the one to load into your agent/LLM app. Organized
  by category, not provider: `embedding_models`, `tool_calling_chat_models`,
  `chat_only_models`, `specialized_models`

## The golden rule

**A live API test result always wins over the metadata dicts.** The
`*_MODEL_META` dicts (`GROQ_MODEL_META`, `GOOGLE_MODEL_META`, etc.) are
reference annotations only — rate limits, capabilities, notes shown next to a
result. They are NEVER the source of truth for FREE vs PAID. Every model gets
a real 1-token (or 1-embedding) API call; the HTTP response decides its status.

Corollary: if a provider has a `/models` discovery endpoint (Groq, Google,
OpenRouter), new/removed models on their end show up automatically next run —
you don't have to edit anything for those to keep working. You only touch
metadata to improve *display* (limits, notes) for a model that's already
being tested fine.

## File structure (top to bottom)

1. Colour/print helpers (`section()`, `note()`)
2. `*_MODEL_META` dicts — one per provider with a static catalog
   (Groq, Google, Agnes, Z.AI, Jina). Note: Groq/Google also have a live
   `/models` fetch, so their META dicts are annotation-only; Agnes/Z.AI/Jina
   have NO discovery endpoint, so their META dict IS the entire catalog —
   a model not listed there is never tested.
3. `SKIP_CHAT_TEST` — model IDs that use a different request shape than a
   normal chat completion (Whisper, TTS, guard models, Google's embedding
   models) and get a lighter "reachability" check instead.
4. Capability icons / `fmt_caps()` / `fmt_num()` / `status_label()`
5. **`classify_model(caps)`** — the classification brain. Takes a model's
   `caps` list, returns `(category, agentic_orchestration_ready, token_cost_profile)`.
   This is the ONLY place category/agentic/token-cost logic lives.
6. One `fetch_<provider>()` + `test_<provider>()` + `run_<provider>()` trio
   per provider (6 total)
7. `PROVIDER_CONFIG` — env var name + base URL per provider, used to build
   `agent_config.json` entries
8. `annotate()` — stamps `category`/`agentic_orchestration_ready`/
   `token_cost_profile` onto every result using `classify_model()`
9. `print_summary()` / `save_report()` / `save_agent_config()`
10. `main()` — reads all 6 API keys from `.env`, calls each provider,
    annotates, prints, saves both output files

## Common update #1 — a provider changed their free model lineup

(e.g. Google retires a model, Groq adds a new open-weight model)

- **If the provider has a `/models` endpoint (Groq, Google, OpenRouter):**
  Nothing to do — next run picks it up automatically via the live test.
  Optionally update the `*_MODEL_META` dict with better notes/limits for
  the new model so the display isn't blank.
- **If the provider has NO `/models` endpoint (Agnes, Z.AI, Jina):**
  You MUST manually add/remove the entry in that provider's `_MODEL_META`
  dict, or the script will never know the model exists. Check their docs
  page each cycle for anything new.

## Common update #2 — add a new free embedding model

**Case A: another model from a provider already in the script** (e.g. Jina
later makes `jina-clip-v2` free too). Just add one entry to that provider's
`_MODEL_META` dict with `"caps"` including `"embedding"`. Nothing else to
touch — `run_<provider>()`, `classify_model()`, and `agent_config.json`'s
`embedding_models` bucket all handle it automatically.

**Case B: a brand new embedding provider** (not already in the script).
Four steps, same pattern Jina followed:
1. Add a `<NAME>_MODEL_META` dict (same shape as `JINA_MODEL_META`) — every
   entry needs `"embedding"` in `"caps"`.
2. Add `test_<name>()` + `run_<name>()` — check that provider's actual
   embeddings request format first (don't assume OpenAI-compatible).
3. Add an entry to `PROVIDER_CONFIG` (env_key + base_url).
4. In `main()`: read its key from `.env`, call
   `annotate("<name>", run_<name>(key))`, add it to the `if not any([...])`
   check, and add it to the provider lists in `print_summary()` calls and
   `save_report()`.

A full worked example of this exact pattern is in the comment block directly
above `JINA_MODEL_META` in the script — copy that, don't write from scratch.

## Common update #3 — the category/agentic/token-cost logic itself is wrong

Everything lives in `classify_model()`. Three things to know:
- `SPECIALIZED_CAPS` is the set of capability tags that force a model into
  `"specialized"` (guard, TTS, image/video gen, etc.) — regardless of
  whether it also has `"chat"`. Add a new specialized capability tag here
  if a future model needs its own bucket.
- `agentic_ready` requires `tool_calling` + `json_mode` + `streaming`
  together. If a provider's tool-calling models don't report `json_mode`
  or `streaming` in their caps even though they support it, you'll get a
  false `agentic_orchestration_ready: false` — check that provider's
  `caps` list in its `_MODEL_META` dict is actually complete.
- `token_cost_profile` is a heuristic, not measured: `"high"` if
  `thinking`/`reasoning` capability is present, `"medium"` for `chat_only`,
  `"low"` otherwise. If this stops matching reality for a given model,
  adjust the heuristic in `classify_model()`, not per-model.

## Common update #4 — a provider's error-handling is wrong (ambiguous status codes)

This has bitten the script twice already (Z.AI, then Google): a provider
returns the SAME HTTP status code (429) for both "genuinely rate limited,
retry later" and "not entitled on your plan at all, retrying is pointless."
If a model shows `FREE (rate limited)` but you know for certain it's
actually paid-only, that provider's `test_<provider>()` function needs the
same fix pattern:
1. Find that provider's error-code / error-response docs.
2. Look at the actual JSON body of a 429/400 response (add a quick
   `print(r.json())` while debugging — remove it after).
3. Find the field that distinguishes "no quota at all" from "rate limited"
   (a business error code, a message substring like `"limit: 0"`, etc.)
4. Branch on that field inside `test_<provider>()`, same as the existing
   Z.AI (`error.code`) and Google (`error.message` substring) examples.

## Windows-specific notes

- The script forces UTF-8 stdout near the top (`sys.stdout.reconfigure`) —
  needed for the emoji status icons. Don't remove this.
- Redirecting output with PowerShell `>` uses UTF-16 and looks garbled when
  read back — read `models_report.txt`/`agent_config.json` directly instead
  of a redirected console log if you need to verify something.

## Before running after ANY edit

```powershell
python -m py_compile list_models_v7.py
```
Catches syntax errors for free, before spending real API calls on a run
that's going to crash partway through anyway.

## Per-provider cadence — what to re-check each cycle

(Merged in from the earlier `UPGRADE_GUIDE.txt`, now retired — this file is
the single source going forward.)

- **Google**: Model families get renamed/replaced aggressively (2.0 → 2.5 →
  3.x → Gemini 4 Carbon/Neon/Hydrogen/Argon, all within 2026). Re-check
  `aistudio.google.com/docs/choosing-a-model` every cycle — it's the best
  single source for "what's current + what's free."
- **Z.AI / Agnes AI / Jina AI**: No discovery endpoint, so literally
  re-read their pricing/docs pages each cycle and manually sync the
  relevant `_MODEL_META` dict (see Common update #1 above).
- **OpenRouter**: Self-updating by design (dynamic fetch) — nothing to do
  here except maybe re-verify the RPM/RPD numbers (20 RPM / 50–1000 RPD)
  haven't changed on OpenRouter's own docs.
- **Groq**: Most stable of the six. Still worth a quick check for newly
  added open-weight models (e.g. Llama 4 Scout/Maverick appeared without
  fanfare).

## Upgrade cycle checklist

```
[ ] 1. Web-search "<provider> free tier models <current month/year>"
       for each of the 6 providers.
[ ] 2. For Google specifically, fetch aistudio.google.com/docs/
       choosing-a-model directly — it states free-vs-paid explicitly
       per model.
[ ] 3. For Z.AI/Agnes AI/Jina AI, fetch their docs/pricing pages directly
       and diff against the current META dict in the script.
[ ] 4. For any NEW provider's test_<name>() function, research its
       error-code docs BEFORE writing the 429 handling (see Common
       update #4 above) — a 5-minute docs search here saves a wrong
       free-tier count later.
[ ] 5. Update META dicts with new/renamed/removed models. Do NOT remove
       the live-test logic — meta changes are annotations only.
[ ] 6. Run `python -m py_compile list_models_v7.py` before running it
       for real — catches syntax errors without spending API calls.
[ ] 7. Run the script end-to-end. Expect a few minutes for a full pass
       (Google alone can test 40–50 models with network round-trips).
[ ] 8. Spot-check anything surprising (a "paid" model suddenly showing
       FREE, or vice versa) against that provider's docs before trusting
       it — could be a real change, or a new flavor of the 429-ambiguity
       bug in Common update #4.
[ ] 9. Confirm models_report.txt / models_report.json / agent_config.json
       were all written and the free-only counts look sane (not 0, not
       suspiciously much higher than last cycle).
```

## Key docs bookmarks

- Groq:        console.groq.com/docs/rate-limits
- Google:      aistudio.google.com/docs/choosing-a-model ,
               ai.google.dev/gemini-api/docs/generate-content/api-errors
- OpenRouter:  openrouter.ai/models?q=:free
- Agnes AI:    agnes-ai.com/doc/overview
- Z.AI:        docs.z.ai , docs.z.ai/api-reference/api-code
- Jina AI:     jina.ai/embeddings (FAQ section has the free-vs-paid model list)

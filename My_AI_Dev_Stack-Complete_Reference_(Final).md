# 🧠 My AI Development Stack — Complete Reference

> Personal reference | Zero-cost | No subscription | Daily reset Goal: Skill development in LLM + Agentic AI + Agent Development — bit by bit

---

## 🎯 My Three Layers — Complete Stack

```
LAYER 1 — CLI/IDE    : OpenCode + Freebuff + GitHub Copilot
                       (coding help — ZERO of your API quota used)

LAYER 2 — API        : Groq + Google AI Studio + Cloudflare Workers AI
                       (LLM calls inside your code/programs)

LAYER 3 — LOCAL      : Ollama + qwen3:4b
                       (local LLM — zero cost, zero internet needed)
```

> ✅ Works with ANY framework: LangChain, LlamaIndex, LangGraph, AutoGen, CrewAI, Haystack, Semantic Kernel, DSPy, smolagents ✅ All providers are OpenAI-compatible — swap base_url + api_key only

---

## 🖥️ LAYER 1 — CLI / IDE (No API Cost)

| Tool | Install | Best For | Your Quota Used? |
| --- | --- | --- | --- |
| **Freebuff CLI** | `npm i -g freebuff` | Daily coding help, no API key needed | ❌ Zero |
| **Freebuff Desktop** | freebuff.com/desktop | Parallel agents, visual workspace | ❌ Zero |
| **OpenCode** | `npm i -g opencode` | Agentic CLI, uses your Groq/Google keys | ✅ Uses yours |
| **GitHub Copilot** | VS Code extension | Inline IDE completion | ❌ Zero |

### Smart Strategy

```
Use Freebuff first    → saves your API quota for actual dev work
Use OpenCode          → when you need specific model control
Use GitHub Copilot    → for inline suggestions while writing code
```

### Freebuff Daily Allowance (100 Freebucks — resets midnight Pacific)

| Model | Free Hours/Day |
| --- | --- |
| Solar Mini 4, Space Bunny Alpha | ∞ Unlimited |
| MiMo 2.6 Flash, Solar Pro 4 | 10 hrs |
| GLM 5.3 Flash, DeepSeek V4.1 Flash | 6 hrs |
| GPT-6 Luna | 5 hrs |
| MiMo 2.6 Pro | 3 hrs |

---

## ⚡ LAYER 2 — LLM API (Your Free Quota)

### 1️⃣ Groq — Speed First

```
Signup  : console.groq.com | Key: GROQ_API_KEY | Card: ❌ No
URL     : https://api.groq.com/openai/v1
Reset   : ✅ Daily
```

| Model | RPM | TPM | RPD | Best For |
| --- | --- | --- | --- | --- |
| `openai/gpt-oss-20b` | 30 | 8,000 | 1,000 | Fast agent steps, tool calls |
| `openai/gpt-oss-120b` | 30 | 8,000 | 1,000 | Complex reasoning, planning |
| `qwen/qwen3.8-27b` | 30 | 8,000 | 1,000 | General purpose |
| `meta-llama/llama-prompt-guard-2-86m` | 30 | 15,000 | 14,400 | 🔐 Prompt injection detection |
| `meta-llama/llama-prompt-guard-2-22m` | 30 | 15,000 | 14,400 | 🔐 Lightweight security check |

> ✅ Each model has its OWN independent RPD bucket — they do NOT share limits ✅ Limits verified from console.groq.com/docs/rate-limits (Oct 2026)

---

### 2️⃣ Google AI Studio — Volume + Long Context

```
Signup  : aistudio.google.com | Key: GOOGLE_API_KEY | Card: ❌ No
URL     : https://generativelanguage.googleapis.com
Reset   : ✅ Daily
```

| Model | RPM | TPM | RPD | Best For |
| --- | --- | --- | --- | --- |
| `gemini-2.0-flash` | 15 | 1M | 1,500 | Long context, RAG, multi-agent |
| `gemini-2.0-flash-lite` | 30 | 1M | 1,500 | High volume, simple tasks |
| `gemini-2.5-flash` | 15 | 1M | 500 | Best reasoning on free tier |
| `gemini-2.5-pro` | 2 | — | 25 | Complex tasks — use sparingly |
| `text-embedding-004` | 100 | — | 1,500 | ✅ FREE embeddings for RAG |

> ✅ Each model has its OWN independent RPD bucket

---

### 3️⃣ Cloudflare Workers AI — Backup / Edge

```
Signup  : dash.cloudflare.com | Key: CF_API_TOKEN | Card: ❌ No
URL     : https://api.cloudflare.com/client/v4/accounts/{id}/ai/run
Reset   : ✅ Daily at 00:00 UTC — 10,000 Neurons/day
```

| Model | Neuron Cost | Use |
| --- | --- | --- |
| `@cf/meta/llama-3.2-1b-instruct` | Low | Ultra light tasks |
| `@cf/meta/llama-3.2-3b-instruct` | Low | Light tasks, backup |
| `@cf/meta/llama-4-scout-17b-16e-instruct` | Medium | Medium tasks |

> ⚠️ Use small models to preserve Neurons. Use Groq/Google for heavy work.

---

## 📊 Daily Capacity Math — Will Limits Stop My Learning?

### Your Total Free Capacity Per Day

```
Groq   (3 models × 1,000 RPD each)  =   3,000 API calls/day  ← verified Oct 2026
Google (3 models × 1,500  RPD each) =   4,500 API calls/day
Cloudflare                           =  10,000 Neurons/day
─────────────────────────────────────────────────────────────
Total API capacity                   =  47,700+ calls/day

Freebuff / GitHub Copilot            =  Does NOT use your quota
Ollama local                         =  Does NOT use your quota
─────────────────────────────────────────────────────────────
ANSWER: Your limits will NEVER block learning ✅
```

### Real API Call Count Per Learning Phase

```
PHASE          WHAT YOU DO               ACTUAL API CALLS/DAY
───────────────────────────────────────────────────────────────
Phase 1        Basic LLM calls           20-50  calls  (tiny)
               Memory practice           10-20  calls  (tiny)

Phase 2        Embedding creation        10-30  calls  (embed only)
               RAG queries               30-60  calls  (embed + generate)

Phase 3        Tool calling practice     40-80  calls  (select + execute)
               MCP integration           20-40  calls  (context + respond)

Phase 4        Single agent runs         50-100 calls  (3-5 calls per run)
               Multi-agent flows         80-150 calls  (5-10 calls per run)

Phase 5        LangGraph workflows       80-150 calls  (each node = 1 call)
               Security checks           20-50  calls  (guard model)
───────────────────────────────────────────────────────────────
WORST CASE DAY (all phases together) =  ~200-300 calls/day

Your daily capacity                  =  47,700+ calls
Headroom                             =  150x more than you need ✅
```

### Per Single Learning Session (2-3 hours)

```
Simple LLM practice         →  10-30  API calls
RAG session                 →  30-60  API calls
Agent coding session        →  50-100 API calls
Full multi-agent test       →  80-150 API calls
─────────────────────────────────────────────────
Typical day of learning     →  100-200 API calls total
Your limit                  →  47,700+ calls
Safe?                       →  200x headroom ✅
```

> **This math will always hold true. Refer to it whenever you feel worried about limits.**

---

## 🧠 The Intelligence Map — When & Why LLM Gets Called

> This is the most important section for understanding LLM + Agentic AI development. Understanding WHEN the LLM thinks vs when code just runs is the core mental model.

---

### 🔵 The Core Rule

```
LLM is called ONLY when you need:
  ✅ Understanding natural language
  ✅ Making a decision / choosing between options
  ✅ Generating / writing text, code, or structured output
  ✅ Reasoning about what to do next

Everything else runs as normal code — no LLM needed:
  ❌ Reading/writing files
  ❌ Calling APIs
  ❌ Searching a database
  ❌ Routing between steps
  ❌ Storing/retrieving memory
```

---

### 📍 Stage 1 — Basic LLM Call (Foundation)

```
USER INPUT
    ↓
[YOUR CODE] — build prompt, format message
    ↓
✅ LLM API CALL → model reads prompt, generates response    ← API CALL HERE
    ↓
[YOUR CODE] — parse response, display or use it

API calls per interaction: 1
Token cost: ~100-500 tokens
```

---

### 📍 Stage 2 — Memory (Where LLM Decides What to Remember)

```
USER MESSAGE
    ↓
[YOUR CODE] — load past messages from SQLite           ← NO API CALL
    ↓
✅ LLM API CALL → sees history + new message, responds ← API CALL HERE
    ↓
[YOUR CODE] — save response to SQLite                  ← NO API CALL
    ↓
[OPTIONAL] If summarizing old history:
✅ LLM API CALL → compress old messages into summary   ← API CALL HERE

API calls per interaction: 1 (or 2 if summarizing)
Memory read/write: local SQLite — zero API cost
```

---

### 📍 Stage 3 — Embeddings (Where LLM Converts Text to Numbers)

```
DOCUMENT (PDF, text, webpage)
    ↓
[YOUR CODE] — chunk document into pieces               ← NO API CALL
    ↓
✅ EMBEDDING API CALL → convert chunk to vector        ← API CALL HERE
   (Google text-embedding-004 or nomic-embed-text local)
    ↓
[YOUR CODE] — store vector in ChromaDB                 ← NO API CALL

When user asks a question:
    ↓
✅ EMBEDDING API CALL → convert question to vector     ← API CALL HERE
    ↓
[YOUR CODE] — search ChromaDB for similar vectors      ← NO API CALL
    ↓
[YOUR CODE] — fetch matching text chunks               ← NO API CALL

KEY INSIGHT: Embedding = converting text to math numbers so
similarity can be calculated. Not a "thinking" call —
just a conversion call. Much cheaper than chat calls.

API calls per document chunk: 1 embed call
API calls per query: 1 embed call + 1 chat call (RAG generation)
```

---

### 📍 Stage 4 — RAG (Retrieval Augmented Generation)

```
USER QUESTION
    ↓
✅ EMBED CALL → question becomes vector                ← API CALL 1
    ↓
[YOUR CODE] — search vector DB, get top 3-5 chunks    ← NO API CALL
    ↓
[YOUR CODE] — build prompt: "Context: {chunks}
              Question: {user question}"               ← NO API CALL
    ↓
✅ LLM API CALL → reads context + question, answers   ← API CALL 2
    ↓
ANSWER TO USER

Total API calls per RAG query: 2 (1 embed + 1 generate)
LLM intelligence here: Reads retrieved context, understands
question, synthesises answer from provided information
```

---

### 📍 Stage 5 — Tool / Function Calling (Where LLM Decides What Action to Take)

```
USER: "What's the weather in Mumbai?"
    ↓
[YOUR CODE] — define available tools:
  - get_weather(city)
  - search_web(query)
  - calculator(expression)                             ← NO API CALL
    ↓
✅ LLM API CALL → reads tools + question,              ← API CALL 1
   decides: "I need get_weather, city=Mumbai"
   returns: {tool: "get_weather", args: {city: "Mumbai"}}
    ↓
[YOUR CODE] — executes get_weather("Mumbai")           ← NO API CALL
             → gets result: "28°C, Humid"
    ↓
✅ LLM API CALL → reads tool result, writes            ← API CALL 2
   final answer: "Mumbai is currently 28°C and humid"
    ↓
ANSWER TO USER

Total API calls: 2 (1 to decide tool + 1 to use result)
LLM intelligence here: Understanding which tool to use,
what arguments to pass, how to interpret the result
```

---

### 📍 Stage 6 — MCP (Model Context Protocol)

```
MCP server runs locally or remotely                    ← NO API CALL
    ↓
[YOUR CODE] — calls MCP server: read_file(), search()  ← NO API CALL
    ↓
[YOUR CODE] — gets MCP response (data/context)         ← NO API CALL
    ↓
[YOUR CODE] — adds MCP data into prompt context        ← NO API CALL
    ↓
✅ LLM API CALL → reads MCP data + user question       ← API CALL HERE
    ↓
ANSWER TO USER

MCP is just a standard way to fetch context/data.
The LLM is called only ONCE at the end to reason over it.
API calls per MCP interaction: 1
```

---

### 📍 Stage 7 — Single Agent (ReAct Loop)

```
The ReAct (Reason + Act) loop — how agents think:

USER GOAL: "Research AI security trends and write a summary"
    ↓
LOOP START:
  ✅ LLM CALL → "What should I do next?"               ← API CALL (Reason)
     LLM says: "Search web for AI security trends"
    ↓
  [CODE] → execute search_web("AI security trends")    ← NO API CALL (Act)
    ↓
  [CODE] → get search results back                     ← NO API CALL
    ↓
  ✅ LLM CALL → "I have results. What next?"           ← API CALL (Reason)
     LLM says: "Write summary from these results"
    ↓
  [CODE] → pass results to LLM                         ← NO API CALL
    ↓
  ✅ LLM CALL → writes final summary                   ← API CALL (Act)
    ↓
  LLM says: "Task complete" → LOOP ENDS
    ↓
FINAL ANSWER

LLM intelligence here: Deciding what action to take,
evaluating if goal is met, knowing when to stop
API calls per agent run: 3-6 (depends on complexity)
```

---

### 📍 Stage 8 — Multi-Agent System

```
USER GOAL: "Analyse this document for security risks"
    ↓
✅ SUPERVISOR LLM CALL → decides which agents to use   ← API CALL 1
   "Send to: SecurityAgent and SummaryAgent"
    ↓
   ┌─────────────────────────────────┐
   │                                 │
✅ SECURITY AGENT LLM CALL           ✅ SUMMARY AGENT LLM CALL
   (finds risks)                       (writes summary)        ← API CALLS 2,3
   │                                 │
   └──────────── results ────────────┘
    ↓
[CODE] — combines agent outputs                        ← NO API CALL
    ↓
✅ SUPERVISOR LLM CALL → reviews combined output       ← API CALL 4
   "Task complete, here is final report"
    ↓
FINAL REPORT

LLM intelligence here: Supervisor decides routing,
each agent reasons independently within its domain
API calls per multi-agent run: 4-10 (1 supervisor + N workers)
```

---

### 📍 Stage 9 — LangGraph (State Machine Workflows)

```
LangGraph = a graph where each NODE is a step, EDGES are transitions

    [START]
       ↓
  [classify_node]  ← ✅ LLM CALL: "What type of request is this?"
       ↓
  (conditional edge — just Python code, no LLM)        ← NO API CALL
   /         \
[rag_node]  [agent_node]
✅ LLM CALL  ✅ LLM CALL  ← each node with LLM = 1 API call
       \         /
    [response_node]      ← ✅ LLM CALL: format final response
       ↓
    [END]

KEY INSIGHT:
  Node WITH LLM    = 1 API call
  Node WITHOUT LLM = 0 API calls (just Python logic)
  Edge/routing     = 0 API calls (just code conditions)

Typical LangGraph flow: 3-6 LLM nodes = 3-6 API calls
```

---

### 📍 Stage 10 — Observability + Security Layer

```
EVERY LLM CALL IN YOUR SYSTEM:
    ↓
[LangSmith] — automatically logs trace                 ← NO API CALL
              (input, output, time, tokens)
    ↓
[BEFORE sending to LLM]:
✅ GUARD MODEL CALL → check for prompt injection       ← API CALL (optional)
   (Groq llama-prompt-guard-2-86m)
    ↓
[AFTER getting LLM response]:
[OPA/Rego] — check output against policy              ← NO API CALL
              (runs locally, pure code)
    ↓
SAFE RESPONSE TO USER

Security API calls: 1 guard call per user input (optional)
OPA policy checks: 0 API calls (local code execution)
```

---

## 🗺️ Complete Intelligence Map — One View

```
COMPONENT        WHERE LLM IS INTELLIGENT           WHERE CODE JUST RUNS
───────────────────────────────────────────────────────────────────────────
LLM Core       → Understanding + responding         Prompt building, parsing
Memory         → Answering with history             Read/write SQLite
Embeddings     → Converting text to vectors         Store/query ChromaDB
RAG            → Synthesising answer from context   Fetch chunks, build prompt
Tool Calling   → Choosing tool + using result       Execute the actual tool
MCP            → Reasoning over fetched data        Call MCP, get data
Single Agent   → Deciding each step in ReAct loop   Execute chosen actions
Multi-Agent    → Each agent's reasoning domain      Route messages, combine results
LangGraph      → Each LLM node in graph             Edge routing, state updates
Security       → Guard model checking input         OPA policy, logging
```

---

## 🧩 10 Core Components — API Call Map

```
COMPONENT            STEP                          LLM API?  SERVICE
──────────────────────────────────────────────────────────────────────────
1. LLM Core          Send prompt / get response    ✅ YES    Groq / Google / Ollama
                     Build prompt template         ❌ NO     Local code

2. Memory            Save to memory                ❌ NO     SQLite (local)
                     Read from memory              ❌ NO     SQLite (local)
                     Summarise old history         ✅ YES    Groq gpt-oss-20b

3. Embeddings        Chunk document                ❌ NO     Local code
                     Create embedding vector       ✅ YES    Google text-embedding-004
                     Store in vector DB            ❌ NO     ChromaDB (local)
                     Query vector DB               ❌ NO     ChromaDB (local)

4. RAG               Load + chunk documents        ❌ NO     LangChain loaders
                     Embed chunks                  ✅ YES    Google text-embedding-004
                     Fetch similar chunks          ❌ NO     Vector DB search
                     Generate answer with context  ✅ YES    Groq / Google

5. Tool Calling      Define tools in code          ❌ NO     Local code
                     LLM selects which tool        ✅ YES    Groq gpt-oss-120b
                     Execute tool                  ❌ NO     Local / external API
                     LLM uses tool result          ✅ YES    Groq / Google

6. MCP               MCP server runs               ❌ NO     Local process
                     MCP fetches data              ❌ NO     Local/API call
                     Pass MCP data to LLM          ✅ YES    Groq / Google

7. Single Agent      Plan next step (ReAct)        ✅ YES    Groq gpt-oss-120b
                     Execute chosen action         ❌ NO     Local code
                     Evaluate if done              ✅ YES    Groq / Google

8. Multi-Agent       Supervisor routes tasks       ✅ YES    Google gemini-2.5-flash
                     Worker agent reasons          ✅ YES    Groq gpt-oss-20b
                     Pass messages / state         ❌ NO     LangGraph state

9. LangGraph         LLM node executes             ✅ YES    Groq / Google
                     Edge condition checked        ❌ NO     Python code
                     State updated                 ❌ NO     Python dict

10. Observability    Log to LangSmith              ❌ NO     LangSmith SDK
    & Security       Check prompt injection        ✅ YES    Groq guard model
                     OPA policy check              ❌ NO     Local OPA engine
```

---

## 💡 Token Consumption Guide

### 🟢 Save Tokens — Do These

| Practice | Saving |
| --- | --- |
| Use Freebuff for coding help | 100% — zero quota |
| Use Ollama local for experiments | 100% — zero quota |
| Use small model for simple tasks | 60-80% cheaper |
| Short system prompts (under 100 words) | 200-500 tokens/call |
| Only last 3-5 messages in history | 1000+ tokens/call |
| Ask for JSON output only | 30-50% saving |
| Clean precise prompts | 40-60% saving |

### 🔴 Waste Tokens — Avoid These

| Bad Practice | Fix |
| --- | --- |
| Full conversation history every call | Only last 3-5 messages |
| Big system prompt with many examples | Minimal system prompt |
| Always asking for chain of thought | Only when needed |
| Big model for simple task | Route to small model |
| Embedding full documents | Chunk first, then embed |
| LLM to format/clean data | Use Python instead |

### 📐 Token Quick Reference

```
1 token ≈ 4 characters ≈ 0.75 words

Call type               Typical tokens
─────────────────────────────────────
Simple LLM call      →  100-500 tokens
With chat history    →  500-2000 tokens
RAG query            →  2000-8000 tokens
Single agent run     →  1000-5000 tokens total
Multi-agent run      →  5000-15000 tokens total
Embedding call       →  100-500 tokens (much cheaper)
Guard model check    →  50-200 tokens (tiny model)
```

---

## 🔌 Framework Compatibility — Works With All

```
✅ LangChain       → set llm = ChatOpenAI(base_url=GROQ_URL, api_key=GROQ_KEY)
✅ LlamaIndex      → set OpenAI(api_base=GROQ_URL, api_key=GROQ_KEY)
✅ LangGraph       → pass any LangChain LLM to graph nodes
✅ AutoGen         → set model_client with Groq/Google endpoint
✅ CrewAI          → set llm with OpenAI-compatible base_url
✅ Haystack        → OpenAIChatGenerator(api_base_url=GROQ_URL)
✅ Semantic Kernel → OpenAIChatCompletion(base_url=GROQ_URL)
✅ DSPy            → dspy.OpenAI(api_base=GROQ_URL)
✅ smolagents      → OpenAIServerModel(api_base=GROQ_URL)

All providers use OpenAI-compatible API — you only change:
  base_url = "https://api.groq.com/openai/v1"  # or Google/Cloudflare
  api_key  = "your_key_here"
  model    = "openai/gpt-oss-20b"              # or any model name
```

### Universal Code Pattern

```python
# Works with ANY framework — just swap these 3 values
from openai import OpenAI

# Groq
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

# Google (OpenAI-compatible endpoint)
client = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Ollama (local)
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # any string works
)

# Call is identical for all three:
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",  # change per provider
    messages=[{"role": "user", "content": "Hello"}]
)
```

---

## 🧠 Smart Provider Routing

| Component | Provider | Model | Why |
| --- | --- | --- | --- |
| LLM Core basics | Ollama | `qwen3:4b` | Zero quota, learn freely |
| LLM Core real test | Groq | `gpt-oss-20b` | Fast, high RPM |
| Memory summarisation | Groq | `gpt-oss-20b` | Simple task |
| Embeddings (local) | Ollama | `nomic-embed-text` | CPU, zero quota |
| Embeddings (API) | Google | `text-embedding-004` | Better quality |
| RAG generation | Google | `gemini-2.0-flash` | Long context |
| Tool selection | Groq | `gpt-oss-120b` | Better reasoning |
| MCP context | Groq | `gpt-oss-20b` | Fast |
| Single Agent | Groq | `gpt-oss-120b` | Reasoning needed |
| Multi-Agent supervisor | Google | `gemini-2.5-flash` | Best free reasoning |
| Multi-Agent workers | Groq | `gpt-oss-20b` | Speed + volume |
| LangGraph complex node | Google | `gemini-2.5-flash` | Quality |
| LangGraph simple node | Groq | `gpt-oss-20b` | Speed + quota |
| Prompt injection check | Groq | `llama-prompt-guard-2-86m` | Built for this |
| Backup / light | Cloudflare | `llama-3.2-3b-instruct` | Preserve quota |

---

## 🖥️ LAYER 3 — Local Models (Ollama, 4GB VRAM)

> GTX 1650 Ti — 4GB VRAM — \~3.5GB available | One model at a time

### Complete 4GB-Safe Model List

| Model | VRAM | Tool Call | Context | Best For | Command |
| --- | --- | --- | --- | --- | --- |
| **qwen3:4b** ⭐ PRIMARY | \~2.5GB | ✅ | 256K | Everything — agents, chat, tools | Installed ✅ |
| **phi4-mini:3.8b** ⭐ CODE | \~2.5GB | ✅ | 128K | Code writing, debugging | Installed ✅ |
| **qwen3.5:2b** | \~2.7GB | ✅ | 256K | Lighter + faster agent tasks | `ollama pull qwen3.5:2b` |
| **llama3.2:3b** | \~2.0GB | ✅ | 128K | Fast routing, simple tasks | `ollama pull llama3.2:3b` |
| **llama3.2:1b** | \~1.3GB | ✅ | 128K | Ultra fast, very light tasks | `ollama pull llama3.2:1b` |
| **gemma3:1b** | \~0.8GB | ✅ | 32K | Minimum VRAM, GPU on monitor | `ollama pull gemma3:1b` |
| **deepseek-r1:1.5b** | \~1.8GB | ⚠️ | 64K | Reasoning / thinking practice | `ollama pull deepseek-r1:1.5b` |
| **nomic-embed-text** 🔐 | CPU | N/A | 8K | Local RAG embeddings | `ollama pull nomic-embed-text` |
| **qwen3-embedding:0.6b** 🔐 | CPU | N/A | 32K | Better local embeddings | `ollama pull qwen3-embedding:0.6b` |

> 🔐 Embedding models run on CPU — no VRAM — load alongside any chat model

### When to Use Local vs Cloud

```
USE LOCAL (Ollama) when:              USE CLOUD (Groq/Google) when:
─────────────────────────────         ────────────────────────────────
✅ Phase 1-2 learning                 ❌ Phase 3-5 advanced work
✅ Experimenting / prototyping        ❌ Need better reasoning quality
✅ No internet / offline              ❌ Multi-agent complex workflows
✅ Save API quota                     ❌ LangGraph with many nodes
✅ Basic tool calling practice        ❌ Production-quality tool selection
✅ Simple RAG with local embeddings   ❌ Large documents (>50K tokens)
✅ Fast iteration                     ❌ Final demo / portfolio piece
```

### One-Time Setup Commands

```bash
ollama pull llama3.2:3b          # fast backup
ollama pull llama3.2:1b          # ultra-light routing
ollama pull nomic-embed-text     # local RAG embeddings (CPU)
ollama pull qwen3-embedding:0.6b # better embeddings (CPU)
ollama list                      # check what's installed
ollama ps                        # check what's loaded in VRAM
```

---

## 🆓 Free Supporting Services (Zero LLM API Cost)

| Need | Tool | Cost |
| --- | --- | --- |
| Vector DB (local) | ChromaDB | ❌ Free forever |
| Vector DB (cloud) | Qdrant free tier | ❌ Free |
| Memory store | SQLite (local) | ❌ Free forever |
| Observability | LangSmith (10K traces/month) | ❌ Free |
| Agent orchestration | LangGraph (open source) | ❌ Free forever |
| MCP servers | Run locally | ❌ Free forever |
| Policy checks | OPA / Rego (local) | ❌ Free forever |
| Agent framework | LangChain / LlamaIndex | ❌ Free forever |

---

## 📅 Learning Roadmap — 5 Phases

```
Phase 1 — Foundation (use Ollama local)
  ├── LLM Core: basic calls, prompting, chat history
  └── Memory: SQLite, conversation state, summarisation

Phase 2 — Data Layer (Ollama local + Google embeddings)
  ├── Embeddings: nomic-embed-text local or Google API
  └── RAG: ChromaDB + LangChain + Gemini generation

Phase 3 — Action Layer (switch to Groq)
  ├── Tool Calling: function calling, tool selection loop
  └── MCP: local MCP server, context integration

Phase 4 — Agent Layer (Groq + Google)
  ├── Single Agent: ReAct loop, planning, tool use
  └── Multi-Agent: Supervisor + Workers, LangGraph

Phase 5 — Production Layer (full stack)
  ├── LangGraph: full state machine, conditional routing
  ├── Observability: LangSmith tracing, debugging
  └── Security: prompt guard + OPA/Rego policy
```

---

## 🔑 Environment Setup (.env)

```bash
# Groq — console.groq.com — Free, no card
GROQ_API_KEY=your_groq_key_here

# Google AI Studio — aistudio.google.com — Free, no card
GOOGLE_API_KEY=your_google_key_here

# Cloudflare — dash.cloudflare.com — Free, no card
CF_ACCOUNT_ID=your_account_id_here
CF_API_TOKEN=your_cf_token_here

# LangSmith — smith.langchain.com — Free tier
LANGCHAIN_API_KEY=your_langsmith_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=my-agentic-ai-project

# Ollama local
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3:4b
```

---

## ✅ SETTLED — Final Stack. No More Searching.

```
❌ RULED OUT FOREVER:
   NVIDIA NIM → one-time credits    | xAI/Grok → one-time $25
   Cerebras   → needs payment now   | AWS Bedrock → not free
   Azure OpenAI → not free          | OpenRouter → 50 RPD too low

✅ CONFIRMED FINAL STACK:

   CLI LAYER  → Freebuff (zero quota) + OpenCode + GitHub Copilot
   API LAYER  → Groq + Google AI Studio + Cloudflare Workers AI
   LOCAL      → Ollama + qwen3:4b (primary)

✅ WORKS WITH: LangChain, LlamaIndex, LangGraph, AutoGen,
               CrewAI, Haystack, Semantic Kernel, DSPy, smolagents
               → All OpenAI-compatible, swap base_url only

✅ DAILY MATH: 47,700+ API calls available
               ~100-200 calls needed for learning
               = 200x headroom. Limits will never block you.
```

> **Stop searching. Start building.** **Your goal is skill development — not perfection.** **This stack covers all 10 components, all 5 phases, all frameworks. 🚀**

---

*Last updated: October 2026 | Verified and confirmed*

---

## 🗂️ Project Structure — Generic Starter Blueprint

> Full project zip: agentic-ai-starter.zip (downloaded separately) This section is a quick reference map — read ABOUT.md in each folder for full detail

```
agentic-ai-starter/
│
├── .env.example          ← Copy to .env — fill your 4 API keys
├── .gitignore            ← Protects .env from git — never commit real keys
├── requirements.txt      ← All pip packages needed
├── main.py               ← FastAPI entry point (write in Phase 9)
├── scripts/setup.sh      ← One-command setup: copies .env, installs deps
│
├── config/               ← Settings + model registry (Phase 1)
│   ├── settings.py       ← Loads .env into Python — import everywhere
│   └── models.py         ← All models + task routing table
│
├── core/                 ← Core building blocks — one folder per skill
│   ├── llm/              ← CENTRAL PIECE — Unified LLM Router
│   │   ├── router.py     ← Route by task, fallback, auto-switch (Phase 1)
│   │   ├── providers.py  ← Build LLM clients per provider (Phase 1)
│   │   └── tracker.py    ← Daily token usage tracking (Phase 10)
│   │
│   ├── memory/           ← Conversation memory — SQLite, zero API cost
│   │   ├── store.py      ← Save/load messages (Phase 2)
│   │   └── summariser.py ← Compress old history with LLM (Phase 2)
│   │
│   ├── embeddings/       ← Text → vectors → ChromaDB
│   │   ├── chunker.py    ← Split docs into chunks — no API call (Phase 3)
│   │   ├── embedder.py   ← Create embedding vectors — API call (Phase 3)
│   │   └── vectorstore.py← Store + search ChromaDB — no API call (Phase 3)
│   │
│   ├── tools/            ← Tools the LLM can choose to call
│   │   ├── base_tool.py  ← Base class all tools inherit (Phase 4)
│   │   ├── web_search.py ← Search the web (Phase 4)
│   │   ├── file_reader.py← Read local files (Phase 4)
│   │   ├── calculator.py ← Safe math evaluation (Phase 4)
│   │   └── rag_search.py ← Search vector store (Phase 4)
│   │
│   └── security/         ← Guard rails + policy
│       ├── prompt_guard.py   ← Groq guard model — 1 API call (Phase 8)
│       ├── input_validator.py← Local checks — no API call (Phase 8)
│       ├── output_validator.py← Local checks — no API call (Phase 8)
│       └── policy.py         ← OPA-style rules — no API call (Phase 8)
│
├── agents/
│   ├── single/           ← One agent, ReAct loop (Phase 5)
│   │   ├── react_agent.py← Reason → Act → Observe loop
│   │   └── prompts.py    ← Short system prompts — save tokens
│   │
│   └── multi/            ← Supervisor + worker agents (Phase 6)
│       ├── supervisor.py ← Breaks goal → routes to workers
│       ├── worker_base.py← Base class all workers inherit
│       └── workers/      ← Individual specialised workers
│
├── graphs/               ← LangGraph workflow definitions (Phase 7)
│   ├── state.py          ← Shared state passed between nodes
│   ├── rag_graph.py      ← RAG as a structured graph
│   ├── agent_graph.py    ← Agent as a structured graph
│   └── security_graph.py ← Security workflow graph
│
├── api/                  ← FastAPI endpoints (Phase 9)
│   ├── routes/chat.py    ← POST /chat
│   ├── routes/agent.py   ← POST /agent/run
│   ├── routes/rag.py     ← POST /rag/index + /rag/query
│   ├── routes/health.py  ← GET /health — no LLM call
│   └── middleware/       ← Logging + rate limiting — no LLM call
│
├── utils/                ← Shared helpers — no LLM calls
│   ├── logger.py         ← Centralised logging (Phase 1)
│   ├── token_counter.py  ← Estimate tokens before calling (Phase 10)
│   └── helpers.py        ← Small reusable functions (Phase 1)
│
├── tests/
│   ├── unit/             ← Mock LLM — zero API cost — run freely
│   └── integration/      ← Real API calls — run sparingly
│
└── data/                 ← Local storage — gitignored, never committed
    ├── chroma/           ← ChromaDB vector store files
    ├── sqlite/           ← Memory + token tracker databases
    └── uploads/          ← Files uploaded for RAG
```

### Which file to write at which phase

```
Phase 1  → config/settings.py, config/models.py,
           core/llm/router.py, core/llm/providers.py,
           utils/logger.py, utils/helpers.py

Phase 2  → core/memory/store.py, core/memory/summariser.py

Phase 3  → core/embeddings/chunker.py,
           core/embeddings/embedder.py,
           core/embeddings/vectorstore.py

Phase 4  → core/tools/base_tool.py + individual tools

Phase 5  → agents/single/react_agent.py, agents/single/prompts.py

Phase 6  → agents/multi/supervisor.py, agents/multi/worker_base.py,
           agents/multi/workers/

Phase 7  → graphs/state.py, graphs/rag_graph.py,
           graphs/agent_graph.py

Phase 8  → core/security/ (all files)

Phase 9  → main.py, api/routes/ (all), api/middleware/

Phase 10 → core/llm/tracker.py, utils/token_counter.py
```

---

## 💡 Local Model — One at a Time Rule

> Important for your GTX 1650 Ti with 4GB VRAM

```
YOUR VRAM          = 4GB total
OS + GPU overhead  = ~0.5GB always used
AVAILABLE          = ~3.5GB for models

One 4B model       = ~2.5GB
Two models together = ~5GB needed ❌ NOT POSSIBLE
```

### How Ollama handles this automatically

```
You call qwen3:4b    → loads into VRAM               ✅
You call phi4-mini   → qwen3:4b unloads automatically
                     → phi4-mini loads               ✅
Switch back          → reloads qwen3:4b (~10-30 sec) ✅

Ollama never crashes — it just swaps.
Switching costs time — so pick ONE primary and stick with it.
```

### Your one-model rule

```
Daily primary    → qwen3:4b  (already installed — best all-rounder)
Switch only when → specifically testing code → phi4-mini:3.8b
                → specifically testing reasoning → deepseek-r1:1.5b
                → GPU also driving monitor → gemma3:1b (smallest)

Never run two    → waste of switching time on 4GB VRAM
```

### Embedding models are the exception

```
nomic-embed-text and qwen3-embedding:0.6b
→ Run on CPU — use ZERO VRAM
→ Can load alongside your chat model
→ Pull once, always available for local RAG
→ No switching needed
```

### Quick VRAM check commands

```bash
ollama ps              # shows what is currently loaded + VRAM used
ollama list            # shows all installed models + size
nvidia-smi             # shows total GPU VRAM usage
```

---

## 🔍 Web Search / Grounding — Core Component

> When your agent or LLM app needs to search the live web for current information. This is what prevents LLM from answering from stale training data.

---

### Why agents need web search

```
LLM training data    → has a knowledge cutoff (stale)
Web search tool      → gives agent access to live current web
Result               → agent answers are grounded in real-time facts

Without web search:  "What are latest AI security CVEs?" → LLM guesses
With web search:     Agent searches → finds real CVEs → answers accurately
```

---

### ✅ Free Web Search Options — Full Comparison

#### 🔑 Needs Free API Key (but free forever / monthly reset)

| Tool | Signup | API Key? | Free Limit | Resets? | MCP? | Best For |
| --- | --- | --- | --- | --- | --- | --- |
| **TinyFish** ⭐ PRIMARY | agent.tinyfish.ai | ✅ Free | 30 req/min | ✅ No cap | ✅ Yes | Best overall — Search + Fetch + MCP |
| **Tavily** | tavily.com | ✅ Free | 1,000/month | ✅ Monthly | ✅ Yes | High quality results |
| **Exa** | exa.ai | ✅ Free | $10 credits/month | ✅ Monthly | ✅ Yes | Neural/semantic search |
| **Brave Search** | api.search.brave.com | ✅ Free | 2,000/month | ✅ Monthly | ❌ No | Independent web index |
| **Serper** | serper.dev | ✅ Free | 2,500 total | ❌ One-time | ❌ No | Google-style results |

#### 🆓 No API Key Needed (truly keyless)

| Tool | Install | Limit | LangChain? | Best For |
| --- | --- | --- | --- | --- |
| **duckduckgo-search** | `pip install duckduckgo-search` | Soft rate limit | ✅ Built-in | Quick experiments, no signup |
| **bits-bie** | `pip install bits-bie[langchain]` | Unlimited | ✅ Yes | DDG + Bing fallback |
| **WebSearchFree** | Self-host Docker | Unlimited | ✅ Tavily-compatible | When DDG rate limits |

---

### 🌟 TinyFish — Why It's Your Best Pick

TinyFish Search and Fetch are free — one signup at agent.tinyfish.ai, one key, that's it.

What makes it special for agents:

| Feature | TinyFish | DDG (no key) |
| --- | --- | --- |
| API key needed | ✅ Free signup | ❌ None |
| Search results | Structured JSON, agent-ready | Basic snippets |
| Page fetching | ✅ Yes — clean Markdown/HTML | ❌ No |
| MCP server | ✅ mcp.tinyfish.ai | ❌ No |
| Rate limit (free) | 30 req/min | Soft, unpredictable |
| LangChain | ✅ pip install tinyfish | ✅ Built-in |
| Used in production | DoorDash, ClassPass, Grubhub | — |
| Avg response time | 360ms | Varies |

```
TinyFish = Search + Fetch in one API key
Search → finds URLs and snippets from live web
Fetch  → fetches full clean page content from those URLs
Both   → FREE on every account
```

---

### 💡 Recommended Stack for You

```
Primary    → TinyFish        (free key, search + fetch + MCP, best quality)
No-signup  → duckduckgo-search (truly keyless, good for quick experiments)
Backup     → Exa             ($10 free credits/month, neural search)
MCP setup  → TinyFish MCP    (mcp.tinyfish.ai — works with OpenCode too)
```

---

### How web search fits in the agent flow

```
USER: "What are the latest prompt injection attacks in 2026?"
    ↓
AGENT THINKS: "I need current info — use web search tool"  ← LLM call
    ↓
AGENT CALLS: search_web("prompt injection attacks 2026")   ← NO LLM call
    ↓
WEB SEARCH: returns 5 results with titles + snippets       ← NO LLM call
    ↓
AGENT READS results + writes answer                        ← LLM call
    ↓
GROUNDED ANSWER based on real current web results

Total LLM API calls: 2
Web search API calls: 1 (free, no quota cost)
```

---

### Quick Install + Usage Reference

```bash
# Option 1 — TinyFish ⭐ RECOMMENDED (free key from agent.tinyfish.ai)
pip install tinyfish
# Add to .env: TINYFISH_API_KEY=your_free_key

# Option 2 — DuckDuckGo (no key at all — truly keyless)
pip install duckduckgo-search langchain-community

# Option 3 — bits-bie (DDG + Bing fallback, LangChain ready)
pip install "bits-bie[langchain]"

# Option 4 — Exa (free $10/month credits)
pip install exa-py
# Add to .env: EXA_API_KEY=your_free_key
```

### MCP Setup (TinyFish — works with OpenCode + Claude Desktop)

```json
{
  "mcpServers": {
    "tinyfish": {
      "url": "https://mcp.tinyfish.ai"
    }
  }
}
```

### Add to .env.example

```bash
# Web Search / Grounding
TINYFISH_API_KEY=your_free_tinyfish_key_here  # agent.tinyfish.ai — free forever
EXA_API_KEY=your_free_exa_key_here            # exa.ai — $10 free credits/month
# DuckDuckGo needs no key at all
```

---

### ⚠️ Honest Limitations

```
DuckDuckGo (no key):
  - Occasionally rate limits if you hammer it
  - No page fetching capability
  - Good enough for experiments only

TinyFish (free key):
  - Free tier: 30 req/min (plenty for learning)
  - Needs signup (one-time, free, no card)
  - Best choice for real agent projects

For learning/experiments     → DDG (no signup needed)
For agent projects/demos     → TinyFish (free key, much better)
For production agents        → TinyFish paid or Brave Search API
```

---

### Updated Component Map Entry

```
COMPONENT         STEP                        LLM API?  SERVICE
──────────────────────────────────────────────────────────────────────
Web Search /      Agent decides to search     ✅ YES    Groq / Google (decision)
Grounding         Execute web search          ❌ NO     DDG / Tavily (free)
                  Parse search results        ❌ NO     Local code
                  Agent reads + answers       ✅ YES    Groq / Google (response)
```

> **Add to requirements.txt:** `duckduckgo-search>=6.0.0` for keyless experiments `tinyfish>=1.0.0` for real agent projects (free key from agent.tinyfish.ai)

---

## 📋 Missing Core Concepts — Complete Addition

---

### 11. Structured Output / JSON Mode

> How LLM returns clean structured data instead of plain text. Critical for agents passing data between steps — without this agents break.

```
WHY IT MATTERS:
  Agent Step 1 returns: "The weather is 28 degrees and humid"  ← hard to parse
  Agent Step 1 returns: {"temp": 28, "condition": "humid"}     ← easy to use

Without structured output → you regex/parse messy text → fragile
With structured output    → you get clean dict/JSON every time → reliable
```

#### When LLM is called vs not

```
Define output schema     → NO API CALL  (just Python class/dict)
Call LLM with schema     → YES API CALL (LLM returns JSON only)
Parse JSON response      → NO API CALL  (just Python json.loads)
```

#### Three ways to get structured output

```
Method 1 — response_format (simplest)
  Tell LLM: "respond only in JSON"
  Works with: Groq, Google, Ollama (qwen3:4b supports it)
  Add to API call: response_format={"type": "json_object"}

Method 2 — Pydantic model (best for LangChain)
  Define a Python class with fields
  LangChain's .with_structured_output(YourClass)
  LLM fills the fields — you get a typed Python object back

Method 3 — Tool/function schema
  Define output as a "tool" with parameters
  LLM "calls" the tool with structured args
  Works across all providers
```

#### Token cost

```
Structured output adds ~50-100 tokens (schema description)
But saves tokens overall (no parsing errors, no retry calls)
Net result: cheaper and more reliable
```

#### Add to requirements.txt

```
pydantic>=2.8.0   # already in requirements — used for output schemas
```

---

### 12. Streaming — Token by Token Response

> How to receive LLM response as it generates, not wait for full response. Essential for FastAPI endpoints and real-time chat UX.

```
Without streaming:
  User waits 5-10 seconds → full response appears at once → bad UX

With streaming:
  Words appear as LLM generates → feels instant → good UX
  Also useful for long agent runs → show progress live
```

#### When LLM is called vs not

```
Start stream request    → YES API CALL  (one call, response trickles back)
Receive each chunk      → NO API CALL   (just reading from open connection)
Process/display chunk   → NO API CALL   (just Python string handling)
```

#### How streaming works

```
Normal call:    send request → wait → get full response
Streaming call: send request → get chunk → get chunk → get chunk → done

Each chunk = a few tokens (words)
Your code reads chunks in a loop and displays/processes each one
```

#### Streaming in FastAPI

```
Use StreamingResponse from FastAPI
Yields chunks from LLM as they arrive
Frontend receives server-sent events (SSE)
Works with all 3 providers (Groq, Google, Ollama)
```

#### Token cost

```
Streaming = same tokens as normal call
No extra cost — just different delivery method
```

---

### 13. Prompt Templates — Managing Prompts

> How to write, reuse and version your prompts properly. Without this — prompts scattered in code, hard to maintain or improve.

```
BAD (hardcoded):
  messages = [{"role": "user", "content": f"Summarise this: {text}"}]

GOOD (template):
  template = PromptTemplate("Summarise this in {style} style: {text}")
  prompt = template.format(style="bullet points", text=my_text)
```

#### When LLM is called vs not

```
Define template      → NO API CALL  (just Python string template)
Fill template        → NO API CALL  (just string substitution)
Send filled prompt   → YES API CALL (this is the actual LLM call)
```

#### Three template types to know

```
PromptTemplate
  → Single string template with variables
  → Use for: simple one-shot prompts

ChatPromptTemplate
  → List of messages (system + human + ai)
  → Use for: chat agents, multi-turn conversations
  → Most common in LangChain agents

FewShotPromptTemplate
  → Includes examples in the prompt
  → Use for: when you need consistent output format
  → Costs more tokens — use sparingly
```

#### Token saving tips for prompts

```
Keep system prompt under 100 words      → saves 200-500 tokens/call
No examples in prompt unless needed     → each example = ~200 tokens
Use variables not hardcoded content     → easier to optimise later
Store prompts in separate prompts.py    → not buried in agent code
Version your prompts like code          → track what works better
```

#### Where prompts live in project

```
agents/single/prompts.py    ← single agent system prompts
agents/multi/prompts.py     ← supervisor + worker prompts
graphs/prompts.py           ← LangGraph node prompts
Keep separate from logic    ← easy to tune without touching agent code
```

---

### 14. Async / Concurrent LLM Calls

> Running multiple LLM calls at the same time instead of one by one. Critical for multi-agent systems where workers should run in parallel.

```
WITHOUT async (sequential):
  Worker 1 runs → waits 2 sec → Worker 2 runs → waits 2 sec → done in 4 sec

WITH async (parallel):
  Worker 1 + Worker 2 run together → both done in 2 sec → 2x faster
```

#### When this matters

```
Multi-agent: 3 workers running in parallel   → 3x faster
RAG: embed multiple chunks at once           → much faster indexing
LangGraph: parallel nodes in graph           → faster workflows
Batch processing: multiple user requests     → higher throughput
```

#### When LLM is called vs not

```
Launch async tasks    → NO API CALL   (just Python async setup)
Each task calls LLM   → YES API CALL  (each task = 1 LLM call)
Gather all results    → NO API CALL   (just Python await gather)
```

#### Key Python tools

```
asyncio.gather()      → run multiple coroutines at once
async/await           → non-blocking LLM calls
ThreadPoolExecutor    → when LLM client is not async-native

LangChain async:
  llm.ainvoke()       → async version of invoke()
  chain.abatch()      → run chain on list of inputs concurrently
```

#### Token cost

```
Parallel calls = same tokens as sequential
Just faster — no extra cost
Watch RPM limit: 3 parallel calls = 3 RPM used at same second
Stay under your provider's RPM (Groq: 30 RPM — verified Oct 2026)
```

---

### 15. Error Handling + Retry Logic

> What to do when API returns rate limit (429), server error (500), or timeout. Without this — your agent crashes on first API hiccup.

```
WITHOUT error handling:
  API returns 429 → agent crashes → user sees error → bad

WITH error handling:
  API returns 429 → wait 2 seconds → retry → success → user sees nothing
```

#### Common errors you will face

```
429 Too Many Requests  → hit RPM limit → wait and retry
500 Server Error       → provider issue → retry or switch provider
401 Unauthorized       → wrong API key → check .env
408 Timeout            → slow response → retry with shorter prompt
ConnectionError        → no internet → fallback to Ollama local
```

#### How the router handles this

```
Error occurs at provider
    ↓
Router catches the error
    ↓
Is LLM_FALLBACK_ENABLED=true?
    ↓ YES
Try next provider in LLM_PROVIDER_ORDER
    ↓
Still fails? → try next → try next → all fail → raise clear error
```

#### Retry pattern (tenacity library)

```
Install: pip install tenacity  (already in requirements.txt)

Decorate your LLM call function with:
  @retry(
    stop=stop_after_attempt(3),     ← try 3 times max
    wait=wait_exponential(min=1, max=10),  ← wait 1, 2, 4 seconds
    retry=retry_if_exception_type(RateLimitError)  ← only retry on 429
  )
```

#### Token cost

```
Failed calls:     tokens may still be charged (check provider docs)
Groq + Google:    only charge for successful responses
Retry calls:      count as fresh API calls against your daily limit
Safety rule:      always set max_retries=3, never infinite retry
```

#### Error types that should NOT retry

```
401 Unauthorized    → fix your API key, retrying won't help
400 Bad Request     → fix your prompt/payload, retrying won't help
422 Validation      → fix your input format, retrying won't help
```

---

### 16. Updated .env — Complete with All Keys

```bash
# ============================================================
# COMPLETE .env REFERENCE — All keys in one place
# ============================================================

# ── LLM API Providers ────────────────────────────────────────
GROQ_API_KEY=your_groq_key              # console.groq.com — free
GOOGLE_API_KEY=your_google_key          # aistudio.google.com — free
CF_ACCOUNT_ID=your_cf_account_id        # dash.cloudflare.com — free
CF_API_TOKEN=your_cf_token              # dash.cloudflare.com — free
OLLAMA_BASE_URL=http://localhost:11434   # local — no key needed
OLLAMA_DEFAULT_MODEL=qwen3:4b

# ── Web Search / Grounding ───────────────────────────────────
TINYFISH_API_KEY=your_tinyfish_key      # agent.tinyfish.ai — free forever
EXA_API_KEY=your_exa_key               # exa.ai — $10 free/month
# DuckDuckGo — no key needed

# ── Observability ────────────────────────────────────────────
LANGCHAIN_API_KEY=your_langsmith_key    # smith.langchain.com — free 10K/month
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=agentic-ai-starter
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com

# ── Router Settings ──────────────────────────────────────────
LLM_PROVIDER_ORDER=groq,google,cloudflare,ollama
LLM_FALLBACK_ENABLED=true
LLM_VERBOSE_LOGGING=false

# ── App Settings ─────────────────────────────────────────────
APP_NAME=agentic-ai-starter
APP_ENV=development
APP_PORT=8000
APP_HOST=0.0.0.0
LOG_LEVEL=INFO
```

---

### 17. Updated Component Map — Complete 11 Components

```
COMPONENT            STEP                          LLM API?  SERVICE
──────────────────────────────────────────────────────────────────────────
1. LLM Core          Send prompt / get response    ✅ YES    Groq / Google / Ollama
                     Build prompt template         ❌ NO     Local code (prompts.py)
                     Structured output schema      ❌ NO     Pydantic / local code
                     Parse structured response     ❌ NO     json.loads / Pydantic

2. Memory            Save to memory                ❌ NO     SQLite (local)
                     Read from memory              ❌ NO     SQLite (local)
                     Summarise old history         ✅ YES    Groq gpt-oss-20b

3. Embeddings        Chunk document                ❌ NO     Local code
                     Create embedding vector       ✅ YES    Google text-embedding-004
                     Store in vector DB            ❌ NO     ChromaDB (local)
                     Query vector DB               ❌ NO     ChromaDB (local)

4. RAG               Load + chunk documents        ❌ NO     LangChain loaders
                     Embed chunks                  ✅ YES    Google text-embedding-004
                     Fetch similar chunks          ❌ NO     Vector DB search
                     Generate answer with context  ✅ YES    Groq / Google

5. Tool Calling      Define tools in code          ❌ NO     Local code
                     LLM selects which tool        ✅ YES    Groq gpt-oss-120b
                     Execute tool                  ❌ NO     Local / external API
                     LLM uses tool result          ✅ YES    Groq / Google

6. MCP               MCP server runs               ❌ NO     Local process
                     MCP fetches data              ❌ NO     Local/API call
                     Pass MCP data to LLM          ✅ YES    Groq / Google

7. Single Agent      Plan next step (ReAct)        ✅ YES    Groq gpt-oss-120b
                     Execute chosen action         ❌ NO     Local code
                     Evaluate if done              ✅ YES    Groq / Google

8. Multi-Agent       Supervisor routes tasks       ✅ YES    Google gemini-2.5-flash
                     Worker agents run parallel    ✅ YES    Groq gpt-oss-20b (async)
                     Pass messages / state         ❌ NO     LangGraph state

9. LangGraph         LLM node executes             ✅ YES    Groq / Google
                     Edge condition checked        ❌ NO     Python code
                     State updated                 ❌ NO     Python dict

10. Observability    Log to LangSmith              ❌ NO     LangSmith SDK
    & Security       Check prompt injection        ✅ YES    Groq guard model
                     OPA policy check              ❌ NO     Local OPA engine

11. Web Search /     Agent decides to search       ✅ YES    Groq / Google (decision)
    Grounding        Execute web search            ❌ NO     TinyFish / DDG (free)
                     Parse search results          ❌ NO     Local code
                     Agent reads + answers         ✅ YES    Groq / Google (response)

── CROSS-CUTTING (applies to all components above) ──────────────
Prompt Templates     Build/fill prompt template    ❌ NO     prompts.py (local)
Structured Output    Define schema                 ❌ NO     Pydantic (local)
                     LLM returns JSON              ✅ YES    response_format=json
Streaming            Receive token chunks          ✅ YES    1 call, streamed back
Async/Parallel       Launch concurrent calls       ❌ NO     asyncio.gather (local)
                     Each concurrent LLM call      ✅ YES    per call
Error Handling       Catch + retry on 429/500      ❌ NO     tenacity (local)
                     Fallback to next provider     ❌ NO     router logic (local)
```

---

## 📦 Updated requirements.txt Additions

```
# Add these to your requirements.txt (some already there)

# Web Search
tinyfish>=1.0.0                  # TinyFish search + fetch (free key)
duckduckgo-search>=6.0.0         # keyless DDG search
exa-py>=1.0.0                    # Exa neural search (free $10/month)

# Structured Output
pydantic>=2.8.0                  # already included — output schemas

# Async
anyio>=4.0.0                     # async support (comes with FastAPI)

# Retry / Error Handling
tenacity>=8.5.0                  # already included — retry decorator

# Streaming
# No extra install — built into openai + langchain clients
```

---

## 🔌 Additional API Providers — OpenRouter + Agnes AI

> These complement Groq + Google AI Studio for your API layer. Both throttle on RPM only — no token anxiety.

---

### 4️⃣ OpenRouter — 38 Free Models, One Key

```
Signup     : openrouter.ai/keys — email or GitHub, no card
Key        : OPENROUTER_API_KEY
Base URL   : https://openrouter.ai/api/v1
Model rule : Free models end with :free suffix (e.g. openai/gpt-oss-120b:free)
Daily Reset: ✅ Yes
```

| Tier | RPM | RPD | Card? | Token billing? |
| --- | --- | --- | --- | --- |
| Free (no credit) | 20 | **50 only** | ❌ No | ❌ No |
| With $10 credit | 20 | **1,000** | ✅ Yes | ❌ No (`:free` models) |

#### Key facts

```
✅ 38 free models — largest free model catalogue available
✅ One key → 300+ total models — swap model string, nothing else changes
✅ Throttle = RPM only — no token limit on free models
✅ OpenAI-compatible — just change base_url
✅ Built-in fallback router: model="openrouter/free:free"
   → auto-selects best available free model for your request
✅ Free Models Router supports vision, tool calling, structured output
⚠️  Free models rotate without warning — never hardcode one model
⚠️  Only 50 RPD on pure free tier — add $10 for 1,000 RPD
⚠️  Free models get rate limited hard at peak hours
```

#### Free model examples (verified June-July 2026)

```
openai/gpt-oss-120b:free   → 131K context, reasoning heavy
openai/gpt-oss-20b:free    → 131K context, fast
openrouter/free:free        → auto-router, picks best free model
Poolside:laguna-xs.2:free   → 262K context
Poolside:laguna-m.1:free    → 262K context
+ 33 more — check openrouter.ai/models?q=:free for current list
```

#### Smart usage pattern

```python
# Never hardcode one free model — use fallback array
models = [
    "openai/gpt-oss-120b:free",
    "openai/gpt-oss-20b:free",
    "openrouter/free:free",        # auto-router as final fallback
]
```

#### .env entry

```bash
OPENROUTER_API_KEY=your_openrouter_key_here  # openrouter.ai/keys — free
```

---

### 5️⃣ Agnes AI — Text + Image + Video Free (Cherry on Top 🍒)

```
Signup     : platform.agnes-ai.com — no card required
Key        : AGNES_API_KEY
Base URL   : https://apihub.agnes-ai.com/v1
Daily Reset: ✅ Yes
Verified   : Sep 13, 2026 (aifree.dev)
```

| Model Type | RPM (Free) | Token limit? | Card? |
| --- | --- | --- | --- |
| Text (`agnes-2.5-flash`, `agnes-2.0-flash`) | **20 RPM** | ❌ No | ❌ No |
| Image generation | 1-20 RPM (resolution based) | ❌ No | ❌ No |
| Video generation | **1 RPM** | ❌ No | ❌ No (limited time) |

#### Free models confirmed

```
Text / Vision:
  agnes-2.5-flash         → 512K context, 65.5K output, tool calling,
                            streaming, vision, reasoning, agent workflows
  agnes-2.0-flash         → 256K context, 64K output, tool calling,
                            streaming, image understanding

Image Generation:
  agnes-image-2.0-flash   → text-to-image, image-to-image
  agnes-image-2.1-flash   → high-density visual generation, image editing

Video Generation (limited time free):
  agnes-video-v2.0        → text-to-video, image-to-video, async task API
```

#### Key facts

```
✅ Only free provider with text + image + video in one key
✅ 512K context (bigger than Groq's 131K)
✅ Tool calling + vision + streaming — all free
✅ OpenAI-compatible — just change base_url
✅ Powers OpenClaw and Hermes agents
✅ Throttle = RPM only — no token limit
✅ Ranked on PinchBench — purpose-built for agentic tools
⚠️  Only 5 core models (not 38 like OpenRouter)
⚠️  Video free tier is a limited-time promotion
⚠️  Newer company — limits "may be adjusted in future"
⚠️  Video is async — create task → poll with video_id
```

#### .env entry

```bash
AGNES_API_KEY=your_agnes_api_key_here  # platform.agnes-ai.com — free
```

---

## 📊 Updated Complete API Provider Comparison

|  | Groq | Google AI Studio | OpenRouter | Agnes AI | Ollama |
| --- | --- | --- | --- | --- | --- |
| **RPM (free)** | 30 | \~10-30 | 20 | 20 | ∞ |
| **RPD (free)** | 1,000/model | \~500-1,500 | 50 (free) / 1K ($10) | No cap | ∞ |
| **Token limit** | 8K TPM | \~250K-1M TPM | ❌ None | ❌ None | ❌ None |
| **Daily reset** | ✅ | ✅ | ✅ | ✅ | N/A |
| **Card needed** | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Models** | 8 | 10+ | **38 free** | 5 | Local |
| **Context** | 131K | 1M | Up to 262K | **512K** | 32-128K |
| **Vision** | ❌ | ✅ | ✅ | ✅ | Model dependent |
| **Image gen** | ❌ | ❌ | ✅ | ✅ | ❌ |
| **Video gen** | ❌ | ❌ | ❌ | ✅ | ❌ |
| **Tool calling** | ✅ | ✅ | ✅ | ✅ | ✅ (qwen3:4b) |
| **Grounding** | ❌ | ✅ | ❌ | ❌ | ❌ |
| **Streaming** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **OpenAI compat** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Data trains AI** | ❌ | ⚠️ Free tier | ❌ | ❌ | ❌ |

---

## 🎯 When to Use Which Provider

```
TASK                              PROVIDER         REASON
──────────────────────────────────────────────────────────────────
Fast agent steps                → Groq            Fastest inference (30 RPM)
Long context / RAG              → Google           1M token context
Prompt injection guard          → Groq             Guard models only here
Reasoning supervisor agent      → Google           Best free reasoning
Model variety / experimentation → OpenRouter       38 free models, 1 key
Model fallback in code          → OpenRouter       Built-in :free auto-router
Image generation                → Agnes AI         Only free option
Vision + large context          → Agnes AI         512K context, free vision
Video generation                → Agnes AI         Only free option available
Offline / zero internet         → Ollama           Local, no quota
Backup when all hit limits      → OpenRouter       Different pool entirely
```

---

## 🔑 Updated .env — All 5 Providers

```bash
# ── LLM API Providers ────────────────────────────────────────
# Groq — console.groq.com — Free, no card
# Throttle: RPM=30, TPM=8K, RPD=1,000 per model (verified Oct 2026)
GROQ_API_KEY=your_groq_api_key_here

# Google AI Studio — aistudio.google.com — Free, no card
# Throttle: ~RPM=10-30, ~TPM=250K-1M, ~RPD=500-1500 (check AI Studio)
GOOGLE_API_KEY=your_google_api_key_here

# OpenRouter — openrouter.ai/keys — Free, no card
# Throttle: RPM=20, RPD=50 (free) / 1,000 ($10 credit) — RPM only, no token limit
# Models: 38 free models with :free suffix — check openrouter.ai/models
OPENROUTER_API_KEY=your_openrouter_api_key_here

# Agnes AI — platform.agnes-ai.com — Free, no card
# Throttle: RPM=20 text, 1 RPM video — RPM only, no token limit
# Models: agnes-2.5-flash, agnes-2.0-flash (text+vision), image, video
AGNES_API_KEY=your_agnes_api_key_here

# Cloudflare Workers AI — dash.cloudflare.com — Free, no card (optional)
CF_ACCOUNT_ID=your_cloudflare_account_id_here
CF_API_TOKEN=your_cloudflare_api_token_here

# Ollama — Local — Zero cost, zero internet
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=qwen3:4b
OLLAMA_EMBED_MODEL=nomic-embed-text

# ── Web Search ───────────────────────────────────────────────
TINYFISH_API_KEY=your_tinyfish_key_here
EXA_API_KEY=your_exa_key_here

# ── Observability ────────────────────────────────────────────
LANGCHAIN_API_KEY=your_langsmith_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=agentic-ai-starter
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com

# ── Router ───────────────────────────────────────────────────
LLM_PROVIDER_ORDER=groq,google,openrouter,agnes,cloudflare,ollama
LLM_FALLBACK_ENABLED=true
LLM_VERBOSE_LOGGING=false

# ── App ──────────────────────────────────────────────────────
APP_NAME=agentic-ai-starter
APP_ENV=development
APP_PORT=8000
APP_HOST=0.0.0.0
LOG_LEVEL=INFO
```

---

## 📐 Token + RPM Math — Complete Reference

> Save this section. Refer to it whenever you plan which provider to use for a task.

---

### Your Complete Daily Capacity

```
PROVIDER        RPM    TPM      RPD          TOKEN LIMIT    THROTTLE TYPE
───────────────────────────────────────────────────────────────────────────
Groq            30     8K       1,000/model  YES — 8K TPM   RPM+TPM+RPD
Google          ~15    ~1M      ~1,500       YES — 1M TPM   RPM+TPM+RPD
OpenRouter      20     None     50/1K($10)   ❌ None        RPM+RPD only
Agnes AI        20     None     No cap       ❌ None        RPM only
Ollama          ∞      ∞        ∞            ❌ None        None (local)
───────────────────────────────────────────────────────────────────────────
Combined day    —      —        36,350+      —              —
Your usage/day  —      —        ~100-300     —              —
Headroom        —      —        100x+        —              ✅ Safe
```

---

### Groq — Per Model Independent Buckets

```
Each model has its OWN independent RPM+TPM+RPD bucket:

Model                         RPM   TPM    RPD      TPD
──────────────────────────────────────────────────────────
gpt-oss-20b                   30    8K     1,000    200K
gpt-oss-120b                  30    8K     1,000    200K
qwen3.8-27b                   30    8K     1,000    200K
llama-prompt-guard-2-86m      30    15K    14,400   500K   ← high RPD
llama-prompt-guard-2-22m      30    15K    14,400   500K   ← high RPD
gpt-oss-safeguard-20b         3     2K     1,000    200K   ← low RPM!
──────────────────────────────────────────────────────────
Chat models total             3 × 1,000  = 3,000 RPD/day
Guard models total            2 × 14,400 = 28,800 RPD/day
```

---

---

## ⏱️ Per Minute Math — All 4 Providers

> This tells you exactly how many calls you can fire per minute and how many tokens you can use per minute on each provider. Verified from official docs where available.

---

### Groq — Per Minute (Verified Oct 2026)

```
RPM = 30 per minute (all chat models)
TPM = 8,000 tokens per minute (all chat models)

What fits in 1 minute at 8K TPM:
  Simple chat call     (~500 tokens)  → 16 calls/min  ✅ RPM=30 is real limit
  With history 5 msgs  (~2,000 tokens) → 4 calls/min  ✅ Fine for most agents
  RAG small chunks     (~4,000 tokens) → 2 calls/min  ✅ Fine
  RAG large doc        (~8,000 tokens) → 1 call/min   ⚠️ TPM becomes limit
  Multi-agent heavy    (~10,000 tokens)→ 0 calls/min  ❌ Over TPM limit → switch to Google

Guard models (llama-prompt-guard):
  RPM = 30 | TPM = 15,000
  Input check (~200 tokens) → 75 checks/min ✅ More than enough

Safeguard model (gpt-oss-safeguard-20b):
  RPM = 3 only → use very sparingly, 3 output checks/min maximum
```

---

### Google AI Studio — Per Minute (\~Approximations)

```
RPM ≈ 15 (gemini-2.0-flash, gemini-2.5-flash)
RPM ≈ 30 (gemini-2.0-flash-lite — highest RPM)
TPM ≈ 1,000,000 per minute ← practically unlimited

What fits in 1 minute at 1M TPM:
  Simple chat call     (~500 tokens)   → 15 calls/min  ✅ RPM is the only limit
  With long history    (~10,000 tokens)→ 15 calls/min  ✅ TPM never the issue
  RAG large document   (~100,000 tokens)→15 calls/min  ✅ TPM still fine
  Entire 1M context    (~1,000,000 tok)→ 1 call/min   ✅ Works — RPM allows it

KEY: With Google, RPM (~15) is always your limit — never TPM
     Google is your go-to for ANY large token calls
```

---

### OpenRouter — Per Minute

```
RPM = 20 (all :free models)
TPM = NONE ← no token limit at all

What fits in 1 minute:
  Any size call → 20 calls/min ✅ RPM is the only limit
  1M token call → still 20 calls/min ✅ No token anxiety

KEY: OpenRouter never blocks you on tokens — only on requests per minute
     Use for high-frequency small calls OR large context calls freely
```

---

### Agnes AI — Per Minute

```
Text models (agnes-2.5-flash, agnes-2.0-flash):
  RPM = 20 | TPM = NONE ← no token limit

Image models:
  RPM = 1-20 (resolution dependent)

Video models:
  RPM = 1 ← async task, poll with video_id

What fits in 1 minute:
  Text call any size → 20 calls/min ✅ No token anxiety
  Image generation   → 1-20 calls/min (varies)
  Video generation   → 1 task/min ← start task, poll for result

KEY: Agnes text models = same as OpenRouter — RPM only, no token limit
     Best for MCP data passing, web grounding, high-frequency small calls
```

---

### Side-by-Side Per Minute Comparison

```
PROVIDER      RPM    TPM          REAL BOTTLENECK
──────────────────────────────────────────────────────────────
Groq          30     8,000        TPM for large calls, RPM for bursts
Google        ~15    ~1,000,000   RPM always (TPM never an issue)
OpenRouter    20     None         RPM only — no token concern ever
Agnes AI      20     None         RPM only — no token concern ever
Ollama        ∞      ∞            Nothing — local, unlimited
──────────────────────────────────────────────────────────────

PRACTICAL CALLS PER MINUTE BY TASK:
Task                    Groq    Google   OpenRouter  Agnes
─────────────────────────────────────────────────────────
Simple chat (~500 tok)   16✅    15✅      20✅        20✅
With history (~2K tok)    4✅    15✅      20✅        20✅
RAG chunks (~5K tok)      1✅    15✅      20✅        20✅
Large doc (~10K tok)      ❌     15✅      20✅        20✅
Guard check (~200 tok)   30✅    N/A       N/A        N/A
Web grounding result      4✅    15✅      20✅        20✅  ← Agnes best
MCP data pass             4✅    15✅      20✅        20✅  ← Agnes best
```

---

### When You Will Hit Per-Minute Limit

```
Groq TPM (8K) hit when:
  → One call > 8,000 tokens (large RAG doc)
  → Multiple calls in same minute > 8,000 tokens total
  Solution: switch that call to Google or OpenRouter

Groq RPM (30) hit when:
  → Multi-agent fires 30+ calls in under 60 seconds
  Solution: add 2 second sleep between agent steps
             OR route workers to Agnes AI (20 RPM, no token limit)

Google RPM (15) hit when:
  → More than 15 calls in 60 seconds
  Solution: spread calls — use OpenRouter or Agnes AI as overflow

OpenRouter RPM (20) hit when:
  → More than 20 calls in 60 seconds
  Solution: Agnes AI as overflow (same RPM but different pool)

Agnes AI RPM (20) hit when:
  → More than 20 text calls in 60 seconds
  Solution: OpenRouter as overflow (same RPM, different pool)

NEVER hit by:
  → Ollama local (unlimited)
  → Token size on OpenRouter or Agnes AI (no token limit)
```

### What 8K TPM Actually Means for Groq (Groq Only Detail)

```
8,000 TPM = 8,000 tokens in and out combined per minute

Typical call sizes:
  Simple prompt + response  → ~500 tokens  → 16 calls/min
  With chat history (5 msg) → ~2,000 tokens → 4 calls/min
  RAG with chunks           → ~5,000 tokens → 1-2 calls/min
  Long document             → ~8,000 tokens → 1 call/min max

RULE: For most learning tasks → RPM (30) is your real limit
      For RAG/long context    → TPM (8K) becomes the bottleneck
      Solution: switch to Google for long context (1M TPM)
```

---

### OpenRouter — Context Window by Model Tier

```
OpenRouter free models range from 8K to 1M context:

LONG CONTEXT FREE MODELS (verified 2026):
  google/gemini-2.0-flash-exp:free   → 1M   context  ← biggest
  deepseek/deepseek-v4-flash:free    → 256K context
  z-ai/glm-5.2:free                  → 128K context (1M claimed, 128K confirmed)
  Poolside/laguna-xs.2:free          → 262K context
  Poolside/laguna-m.1:free           → 262K context
  MoonshotAI/kimi-k2.6:free          → 262K context
  Google/gemma-4-31b:free            → 262K context
  NVIDIA/nemotron-3-nano-omni:free   → 256K context
  meta-llama/llama-3.1-70b:free      → 128K context
  meta-llama/llama-3.1-8b:free       → 128K context
  openai/gpt-oss-120b:free           → 131K context
  openai/gpt-oss-20b:free            → 131K context
  openrouter/free:free (auto-router) → 200K context

SHORT CONTEXT FREE MODELS:
  Various 8K-32K models also available
  Check: openrouter.ai/models?q=:free for current list

⚠️ Models rotate without warning — always use fallback array
⚠️ Context window on :free can differ from paid version
```

---

### Your Use Pattern — Which Provider for What

```
TASK                              PROVIDER       MODEL              WHY
──────────────────────────────────────────────────────────────────────────────────
Web grounding result → LLM        Agnes AI       agnes-2.5-flash    RPM only, no token anxiety
MCP data → LLM pass               Agnes AI       agnes-2.5-flash    RPM only, no token anxiety
Simple tool decisions             Agnes AI       agnes-2.0-flash    RPM only, fast
Light summarisation               OpenRouter     openrouter/free    No token limit, 38 models
Model variety testing             OpenRouter     any :free model    38 free models in 1 key
Long context RAG (small chunks)   Groq           gpt-oss-20b        Fast, 131K ctx, 1K RPD
Short chat with history           Groq           gpt-oss-20b        Fast, low latency
Complex agent reasoning           Groq           gpt-oss-120b       Better reasoning
Prompt injection check            Groq           llama-guard-86m    Only guard models here
RAG with large documents          Google         gemini-2.0-flash   1M TPM, 1M context
Very long conversation history    Google         gemini-2.0-flash   1M context window
Multi-agent supervisor            Google         gemini-2.5-flash   Best free reasoning
Long context via OpenRouter       OpenRouter     gemini-flash:free  262K-1M free models
Offline / zero quota              Ollama         qwen3:4b           Local, unlimited
Image generation                  Agnes AI       agnes-image-2.1    Only free option
Video generation                  Agnes AI       agnes-video-v2.0   Only free option
```

---

### Dead Simple Rule — Memorise This

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│  Small payload + high frequency → Agnes / OpenRouter   │
│  (web search, MCP, tool routing, grounding)            │
│  Throttle = RPM only → no token anxiety                │
│                                                         │
│  Medium payload + moderate frequency → Groq            │
│  (chat history, RAG small chunks, agent steps)         │
│  Watch 8K TPM for large calls                          │
│                                                         │
│  Large payload + long context → Google                 │
│  (big RAG docs, long history, document analysis)       │
│  1M TPM = almost never hit limit                       │
│                                                         │
│  Long context via OpenRouter → :free models 128K-1M   │
│  (when Groq/Google hit RPD — different pool entirely)  │
│                                                         │
│  Offline / experiments → Ollama local                  │
│  No limit, no internet, no quota                       │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

### Real Learning Session — API Call Budget

```
PHASE          TASK                    CALLS   TOKENS/CALL  PROVIDER
────────────────────────────────────────────────────────────────────
Phase 1-2      Basic LLM calls         20-50   ~500         Ollama → Groq
               Memory practice         10-20   ~1,000       Groq
Phase 3        Embedding chunks        10-30   ~200 each    Google embed
               RAG queries             20-40   ~3,000       Google flash
Phase 4        Tool calling            40-80   ~1,000       Groq
               Web grounding           20-40   ~500         Agnes AI
               MCP integration         10-20   ~500         Agnes AI
Phase 5        Single agent runs       50-100  ~2,000       Groq
Phase 6        Multi-agent             80-150  ~3,000       Groq+Google
Phase 7        LangGraph flows         80-150  ~2,000       Groq+Google
────────────────────────────────────────────────────────────────────
Worst case day                         ~300    —
Your capacity                          36,350+ —
Headroom                               100x    ✅ Never blocked
```

---

### When You Will Actually Hit a Limit (Rare)

```
Scenario: Agent fires 5 quick calls in a loop
  → Groq: 5 calls × 2K tokens = 10K tokens → over 8K TPM
  → Get 429 error on that minute
  → Solution: add 2 sec sleep between calls
               OR route next call to Agnes AI (no token limit)
               OR fallback to Google (1M TPM)

Scenario: RAG over a 50-page document
  → Groq: single call may be 10K+ tokens → over 8K TPM
  → Solution: always use Google for large documents
               gemini-2.0-flash handles 1M tokens easily

Scenario: Running out of Groq RPD (1,000/day)
  → Solution: OpenRouter is a completely separate pool
               38 free models, different infrastructure
               Keep OPENROUTER_API_KEY as your backup

Scenario: OpenRouter free RPD (50/day) exhausted
  → Add $10 credit → jumps to 1,000 RPD
  → Or use Agnes AI (no RPD cap) as alternative
```

---

## 🔗 Official URLs — Latest Models + Limits Reference

> Bookmark these. Always verify here before trusting any doc or blog post. Limits change without notice — these are the source of truth.

---

### Groq

| What | URL |
| --- | --- |
| **Rate limits (official docs)** | [https://console.groq.com/docs/rate-limits](https://console.groq.com/docs/rate-limits) |
| **YOUR org's live limits** | [https://console.groq.com/settings/limits](https://console.groq.com/settings/limits) |
| **All available models** | [https://console.groq.com/docs/models](https://console.groq.com/docs/models) |

```
⚠️  Always check console.groq.com/settings/limits for YOUR
    actual org limits — docs show defaults, your account may differ
```

---

### Google AI Studio

| What | URL |
| --- | --- |
| **YOUR project's live rate limits** | [https://aistudio.google.com/rate-limit](https://aistudio.google.com/rate-limit) |
| **All available models** | [https://aistudio.google.com/models](https://aistudio.google.com/models) |
| **API docs** | [https://ai.google.dev/gemini-api/docs/rate-limits](https://ai.google.dev/gemini-api/docs/rate-limits) |

```
⚠️  Google no longer publishes fixed public tables (Sep 2026)
    YOUR real limits are only visible at aistudio.google.com/rate-limit
    Limits vary by project, account tier, and usage history
```

---

### OpenRouter

| What | URL |
| --- | --- |
| **Free models — sorted by context (high to low)** | [https://openrouter.ai/models?variant=free&order=context-high-to-low](https://openrouter.ai/models?variant=free&order=context-high-to-low) |
| **All free models** | [https://openrouter.ai/models?q=:free](https://openrouter.ai/models?q=:free) |
| **Rate limits docs** | [https://openrouter.ai/docs/api-reference/limits](https://openrouter.ai/docs/api-reference/limits) |
| **Your account limits** | [https://openrouter.ai/settings/limits](https://openrouter.ai/settings/limits) |

```
✅  The context-high-to-low URL is the best bookmark
    Shows you which free models have the biggest context right now
    Models rotate — re-check this page before every new project
```

---

### Agnes AI

| What | URL |
| --- | --- |
| **Pricing + limits (official)** | [https://www.agnes-ai.com/en/docs/pricing](https://www.agnes-ai.com/en/docs/pricing) |
| **Model catalog (GitHub)** | [https://github.com/AgnesAI-Labs/AgnesAI-Models/blob/main/MODEL_CATALOG.md](https://github.com/AgnesAI-Labs/AgnesAI-Models/blob/main/MODEL_CATALOG.md) |
| **API platform + keys** | [https://platform.agnes-ai.com](https://platform.agnes-ai.com) |
| **Full docs** | [https://agnes-ai.com/doc/overview](https://agnes-ai.com/doc/overview) |
| **Token plan FAQ** | [https://github.com/AgnesAI-Labs/AgnesAI-Models/blob/main/docs/TOKEN_PLAN_FAQ.md](https://github.com/AgnesAI-Labs/AgnesAI-Models/blob/main/docs/TOKEN_PLAN_FAQ.md) |

```
✅  Free tier: 20 RPM text, 1 RPM video — RPM only, no token limit
⚠️  Video free pricing is limited-time — check pricing URL to confirm
```

---

### Quick Reference — All 4 Provider Limit URLs

```
Groq docs     → console.groq.com/docs/rate-limits
Groq yours    → console.groq.com/settings/limits
Google yours  → aistudio.google.com/rate-limit
OpenRouter    → openrouter.ai/models?variant=free&order=context-high-to-low
Agnes AI      → agnes-ai.com/en/docs/pricing
```

> **Rule: When in doubt — always check the provider's own page, not a blog post, not this document. Limits change without notice.**

---

## 🌐 LLM Web Apps — Chat Interface Layer

> These are browser-based chat tools — NOT for writing code. Use these for: long research chats, document creation, file reading, web search, saving outputs. Verified by Saurabh — zero cost, no switching pain.

---

## 🎯 Your Lean Web App Stack

### PRIMARY — Use Daily in This Order

| # | Platform | URL | Best For |
| --- | --- | --- | --- |
| 1 | **HuggingChat** | huggingface.co/chat | Long chat, trusted OSS models, web search toggle |
| 2 | **Qwen Chat** | chat.qwenlm.ai | Long context + web search built in, no token walls |
| 3 | **Mistral Le Chat** | chat.mistral.ai | Doc/export creation — Canvas mode |
| 4 | **Microsoft Copilot** | copilot.microsoft.com | Live web search + citations, GPT quality, always on |
| 5 | **Meta AI** | meta.ai | Truly unlimited overflow, web search always on |

### STRATEGIC — High Quality, Use Sparingly

| Platform | URL | Best For |
| --- | --- | --- |
| **Claude.ai** | claude.ai | Final MD/doc creation, cheat sheets, MCP connectors |
| **Gemini** | gemini.google.com | Save outputs directly to Google Docs / Drive |

### ZERO FRICTION — No Login Needed

| Platform | URL | Best For |
| --- | --- | --- |
| **Duck.ai** | duck.ai | Privacy-first, no account, multi-model, quick queries |

---

## 📊 Full Comparison — Long Chat, File I/O, MCP, Web Search

| Platform | Context / Chat Length | File Read | File Write / Export | MCP Connectors | Web Search | Free Tier |
| --- | --- | --- | --- | --- | --- | --- |
| **HuggingChat** | Long — model dependent (up to 128K) | ✅ PDF, TXT, DOCX upload | ❌ No export | ❌ No | ✅ Toggle on/off | ✅ Free forever |
| **Qwen Chat** | Very long — up to 1M context | ✅ File upload | ❌ No export | ❌ No | ✅ Built-in always | ✅ Free forever |
| **Mistral Le Chat** | Long — up to 128K | ✅ File upload | ✅ Canvas mode → export DOCX/PDF | ❌ No | ✅ Web search | ✅ Free tier |
| **Microsoft Copilot** | Medium — \~32K | ❌ Limited | ❌ No | ❌ No | ✅ Live Bing citations | ✅ Free forever |
| **Meta AI** | Unlimited feel — no hard cap | ❌ No file upload | ❌ No | ❌ No | ✅ Always on | ✅ Free forever |
| **Claude.ai** | 200K context | ✅ PDF, DOCX, images, code | ✅ Artifacts — MD, HTML, code | ✅ Yes — MCP servers | ✅ Web search | ✅ Free tier (limited) |
| **Gemini** | 1M context | ✅ PDF, images, Drive files | ✅ Save to Google Docs/Drive | ✅ Google Workspace | ✅ Google Search grounding | ✅ Free forever |
| **Duck.ai** | Short — session only | ❌ No | ❌ No | ❌ No | ❌ No | ✅ No login ever |

---

## 🔄 Rule of Thumb — When to Use What

```
TASK                              PLATFORM
─────────────────────────────────────────────────────────────
Heavy querying daily             → HuggingChat + Qwen + Meta AI
Live web research with citations → Microsoft Copilot + Meta AI
Long context document work       → Qwen Chat (1M context free)
Document creation + export       → Mistral Le Chat (Canvas mode)
Final quality output / cheat MD  → Claude.ai (save your tokens)
Save everything to Drive         → Gemini → Google Docs
MCP connectors in chat           → Claude.ai only
No login quick query             → Duck.ai (zero friction)
Image generation in chat         → Copilot / Meta AI / Gemini
```

---

## 🔌 MCP Connectors — Which Web Apps Support It

```
Claude.ai     ✅ Full MCP support — connect GitHub, Drive, Notion,
                 Slack, databases and more directly in chat
                 Settings → Integrations → Add MCP server

Gemini        ✅ Google Workspace connectors (Drive, Docs, Gmail,
                 Calendar) — native Google ecosystem only

Microsoft     ⚠️ Limited — Microsoft 365 connectors only
Copilot          (Word, Excel, Teams) on paid plan

HuggingChat   ❌ No MCP support
Qwen Chat     ❌ No MCP support
Mistral       ❌ No MCP support
Meta AI       ❌ No MCP support
Duck.ai       ❌ No MCP support
```

---

## 🔍 Web Search / Grounding — Detail

```
Microsoft Copilot → Live Bing search, always on, cites sources
                    Best for: current news, latest docs, live data

Meta AI          → Live web search always on, no toggle needed
                   Best for: quick facts, overflow queries

Qwen Chat        → Built-in web search, great for long research
                   Best for: deep research with long context

HuggingChat      → Toggle web search on/off per conversation
                   Best for: controlled research sessions

Claude.ai        → Web search available (free tier limited)
                   Best for: verified, high-quality grounded answers

Gemini           → Google Search grounding, real-time results
                   Best for: Google ecosystem, save to Docs

Mistral Le Chat  → Web search available
                   Best for: research before Canvas export

Duck.ai          → No web search — local model only
                   Best for: private queries, no tracking
```

---

## 📁 File Read / Write — Detail

```
BEST FOR READING FILES:
  Claude.ai   → PDF, DOCX, images, code, CSV — best file understanding
  Gemini      → PDF, images, Google Drive files directly
  Qwen Chat   → File upload with long context (1M tokens)
  HuggingChat → PDF, TXT, DOCX upload

BEST FOR WRITING / EXPORTING:
  Claude.ai       → Artifacts: MD, HTML, React, SVG, code files
  Mistral Le Chat → Canvas mode: export as DOCX or PDF
  Gemini          → Save directly to Google Docs / Drive

NO FILE SUPPORT:
  Meta AI    → No file upload or export
  Copilot    → Very limited
  Duck.ai    → No file support
```

---

## 💡 How This Fits Your Overall Stack

```
WEB APP LAYER  (chat, research, docs)
  Daily heavy use    → HuggingChat, Qwen, Meta AI
  Web research       → Copilot, Meta AI
  Doc creation       → Mistral Canvas
  Quality output     → Claude.ai
  Save to Drive      → Gemini

         ↕ complement each other ↕

API LAYER  (inside your code / programs)
  Fast calls         → Groq
  Long context       → Google AI Studio
  Model variety      → OpenRouter
  High frequency     → Agnes AI
  Local              → Ollama

         ↕ both layers use ↕

CLI LAYER  (coding help)
  Terminal agents    → OpenCode, Freebuff
  IDE completion     → GitHub Copilot
```

---

## ✅ Free Tier Summary — Web Apps

| Platform | Free Forever? | Login Required? | Limit |
| --- | --- | --- | --- |
| HuggingChat | ✅ Yes | ✅ Yes (free) | Model dependent |
| Qwen Chat | ✅ Yes | ✅ Yes (free) | Generous daily |
| Mistral Le Chat | ✅ Yes | ✅ Yes (free) | Rate limited |
| Microsoft Copilot | ✅ Yes | ✅ Microsoft account | Daily message limit |
| Meta AI | ✅ Yes | ⚠️ Optional | Truly unlimited feel |
| Claude.ai | ✅ Yes (limited) | ✅ Yes (free) | Daily message cap |
| Gemini | ✅ Yes | ✅ Google account | Daily limit |
| Duck.ai | ✅ Yes | ❌ No login | Session only |

---

## ✅ Final Confirmed — All Models + Limits + Core Features

> Verified Oct 2026 — Source of truth for your entire API stack. All numbers confirmed from official provider documentation.

---

### Groq — Verified Oct 2026

| Model | RPM | TPM | RPD | TPD | Capabilities |
| --- | --- | --- | --- | --- | --- |
| `openai/gpt-oss-20b` | 30 | 8,000 | 1,000 | 200,000 | 💬 chat · 🔧 tools · 🌐 browser · 📋 json · ⚡ stream · 💻 code |
| `openai/gpt-oss-120b` | 30 | 8,000 | 1,000 | 200,000 | 💬 chat · 🔧 tools · 🌐 browser · 📋 json · ⚡ stream · 💻 code |
| `qwen/qwen3.8-27b` | 30 | 8,000 | 1,000 | 200,000 | 💬 chat · 🔧 tools · 📋 json · ⚡ stream |
| `llama-prompt-guard-2-86m` | 30 | 15,000 | 14,400 | 500,000 | 🔐 prompt injection detection |
| `llama-prompt-guard-2-22m` | 30 | 15,000 | 14,400 | 500,000 | 🔐 lightweight guard |
| `gpt-oss-safeguard-20b` | 3 | 2,000 | 1,000 | 200,000 | 🛡️ output safety guard |
| `whisper-large-v3` | 20 | — | 2,000 | — | 🎙️ transcription · 🌍 translation |
| `whisper-large-v3-turbo` | 20 | — | 2,000 | — | 🎙️ faster transcription |
| `orpheus-v1-english` | 10 | 1,200 | 100 | 3,600 | 🔊 text to speech |

> Verify YOUR org limits: [https://console.groq.com/settings/limits](https://console.groq.com/settings/limits)

---

### Google AI Studio — \~Approximations (Sep 2026)

| Model | RPM | TPM | RPD | Context | Capabilities |
| --- | --- | --- | --- | --- | --- |
| `gemini-2.5-flash` | \~10 | \~1M | \~500 | 1M | 💬 🔧 📋 ⚡ 👁️ 🌍 🧠 💻 🎙️ 🎬 |
| `gemini-2.0-flash` | \~15 | \~1M | \~1,500 | 1M | 💬 🔧 📋 ⚡ 👁️ 🌍 💻 |
| `gemini-2.0-flash-lite` | \~30 | \~1M | \~1,500 | 1M | 💬 🔧 📋 ⚡ 👁️ |
| `gemini-2.5-pro` | \~5 | \~250K | \~50 | 2M | 💬 🔧 📋 ⚡ 👁️ 🌍 🧠 💻 |
| `text-embedding-004` | \~100 | — | \~1,500 | 2K | 🔢 embedding · 📚 RAG |

> Verify YOUR project limits: [https://aistudio.google.com/rate-limit](https://aistudio.google.com/rate-limit)

---

### OpenRouter — Live :free Models

| Limit | Value | Token Limit |
| --- | --- | --- |
| RPM | 20 | ❌ None — RPM only |
| RPD | 50 free / 1,000 with $10 | ❌ None |
| Context | 8K → 1M (model dependent) | ❌ None |
| Capabilities | 💬 🔧 📋 ⚡ 👁️ (varies by model) | — |

> Live free models sorted by context: [https://openrouter.ai/models?variant=free&order=context-high-to-low](https://openrouter.ai/models?variant=free&order=context-high-to-low)

---

### Agnes AI — Verified Sep 2026

| Model | RPM | TPM | RPD | Context | Capabilities |
| --- | --- | --- | --- | --- | --- |
| `agnes-2.5-flash` | 20 | None | None | 512K | 💬 🔧 📋 ⚡ 👁️ 🧠 💻 |
| `agnes-2.0-flash` | 20 | None | None | 256K | 💬 🔧 📋 ⚡ 👁️ |
| `agnes-image-2.0-flash` | 20 | None | None | — | 🖼️ img_gen · 🖼️ img2img |
| `agnes-image-2.1-flash` | 20 | None | None | — | 🖼️ hd_visual · ✏️ img_edit |
| `agnes-video-v2.0` | 1 | None | None | — | 🎬 txt2vid · 🎬 img2vid ⚠️ limited time |

> Verify limits: [https://www.agnes-ai.com/en/docs/pricing](https://www.agnes-ai.com/en/docs/pricing)

---

## 🎯 Core LLM Dev Features — All Covered

| Feature | Provider | Model | Notes |
| --- | --- | --- | --- |
| **💬 Chat / LLM Core** | All | Any chat model | Foundation of everything |
| **🔧 Tool Calling** | Groq, Google, OpenRouter, Agnes | gpt-oss-20b, gemini-2.0-flash, agnes-2.5-flash | 2 LLM calls per tool use |
| **🔌 MCP (via code)** | All | Any OpenAI-compatible | Just swap base_url + api_key |
| **⚡ Streaming** | All | Any chat model | Built into all providers |
| **📋 JSON / Structured Output** | All | Any chat model | Pydantic + response_format |
| **🔢 Embeddings** | Google, Ollama | text-embedding-004, nomic-embed-text | For RAG — cheap calls |
| **📚 RAG** | Google + Ollama | gemini-2.0-flash + ChromaDB | Embed → store → retrieve → generate |
| **👁️ Vision** | Google, Agnes, OpenRouter | gemini-2.0-flash, agnes-2.5-flash | Image understanding |
| **🔐 Security Guard** | Groq only | llama-prompt-guard-2-86m | Prompt injection detection |
| **🌍 Web Grounding** | Google (native), TinyFish (tool) | gemini-2.0-flash, any model | Live web data in LLM calls |
| **🧠 Long Context** | Google, Agnes, OpenRouter | gemini-2.0-flash (1M), agnes-2.5-flash (512K) | Large docs, long history |
| **💻 Code Execution** | Google, Groq | gemini-2.5-flash, gpt-oss-20b | Run code in sandbox |
| **🏠 Local / Offline** | Ollama | qwen3:4b | Zero cost, zero internet |
| **🖼️ Image Generation** | Agnes AI only | agnes-image-2.1-flash | Free, RPM only |
| **🎬 Video Generation** | Agnes AI only | agnes-video-v2.0 | Free limited time, async |
| **🔊 Text to Speech** | Groq only | orpheus-v1-english | RPD=100 use sparingly |
| **🎙️ Audio Transcription** | Groq only | whisper-large-v3 | RPD=2,000 |

---

## 🏆 Stack Completeness Score

```
NEED                              COVERED BY                    STATUS
──────────────────────────────────────────────────────────────────────
Fast API inference                Groq gpt-oss-20b              ✅
Complex reasoning                 Groq gpt-oss-120b             ✅
Long context (1M+)                Google gemini-2.0-flash       ✅
High frequency no token limit     Agnes AI + OpenRouter         ✅
Model variety (38+ models)        OpenRouter :free              ✅
Security guard                    Groq guard models             ✅
Embeddings for RAG                Google text-embedding-004     ✅
Local offline                     Ollama qwen3:4b               ✅
Image generation                  Agnes AI                      ✅
Video generation                  Agnes AI                      ✅
Web grounding in agents           TinyFish + Google             ✅
MCP in code                       All (OpenAI-compatible)       ✅
Tool calling                      Groq + Google + Agnes         ✅
Streaming                         All providers                 ✅
Structured output                 All providers                 ✅
──────────────────────────────────────────────────────────────────────
TOTAL                             15 / 15 needs covered         ✅ 100%
```

> **This is your complete, verified, zero-cost LLM API stack.** **Every feature you need for LLM + Agent + Agentic AI development is covered.** **No gaps. No missing pieces. 🚀**
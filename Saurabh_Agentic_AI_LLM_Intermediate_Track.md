# Saurabh — Agentic AI / LLM Intermediate Track

*For Cloud Security, Cloud Automation & DevSecOps context — agent development + daily-use fluency with Claude/Codex/Gemini*

**Ground rule (carried over from the main Roadmap):** this track runs in leftover time only — evenings, weekends, 20–40 minute sessions. It never takes time from cert prep or interview rehearsal. The goal is a credible "intermediate" story, not mastery.

---

## Why This Matters (and why it stays parallel, not primary)

Companies hiring for Cloud Security/Automation/DevSecOps increasingly expect candidates to be agentic-AI-literate — not as AI engineers, but as practitioners who use agents daily and understand the security implications of agents others build. This is a real, growing expectation — but your market research already confirmed it appears in a minority of postings today, so it stays a differentiator you build in parallel, not a blocker to the job search.

---

## The Target Bar: What "Intermediate" Actually Means

Be able to, in an interview or on the job:

1. Build a simple tool-calling agent (not just a chatbot) that does something real
2. Explain MCP (Model Context Protocol), RAG, and agent memory at a working level — not textbook definitions, but "here's how I used this"
3. Use Claude Code, Codex, or Gemini's agentic CLI tools for real daily tasks — not just chat Q&A
4. Speak credibly to agent security: tool-access scope, prompt injection risk, data boundaries, permission design — this is the angle that connects directly back to your Cloud Security identity
5. Point to one working artifact, even a modest one, rather than only describing concepts

That's the whole bar. No need for LangChain internals, model fine-tuning, or production-scale agent orchestration.

---

## What You've Already Built — Don't Restart, Compound

- Local AI dev stack: Ollama (qwen3:4b, phi4-mini) + Groq + Google AI Studio free tiers
- Mid-way through the 10 core Agentic AI components curriculum (LLM Core, Memory, Embeddings, RAG, Tools, MCP, Single Agent, Multi-Agent, LangGraph, Observability+Security)
- A security-focused LangGraph project in progress
- A personal Claude-API chatbot build (Streamlit + FastAPI, SQLite session persistence)
- Oracle Agentic AI Foundations Associate — free cert, no deadline pressure

You are not starting from zero here. The task is to finish and apply what's already started, pointed specifically at your domain.

---

## High-Value Agent Use Cases — Specific to Your Domain

*Pick ONE to actually build well rather than sketching all six. A single working agent beats six ideas.*

1. **OPA/Rego Policy-Drafting Assistant** — feed it a cloud resource config (Terraform snippet or JSON); it drafts a candidate Rego rule plus a plain-English explanation of what it blocks and why. Directly extends your strongest existing skill.
2. **IaC Security Review Agent** — runs Checkov/Trivy/KICS against a repo, summarizes findings by severity, and drafts a remediation PR description. This is the single best fit for your resume — it's literally your daily workflow, automated.
3. **CSPM Findings Triage Agent** — pulls Wiz (or any CSPM) findings via API, prioritizes by risk/attack-path, and drafts a ticket summary. Ties your CSPM learning (Wiz) directly to agent-building.
4. **CI/CD Failure Summarizer** — reads a GitHub Actions log, explains the failure in plain language, and suggests a likely fix. Small, fast to build, immediately useful on your actual job.
5. **Daily Cloud Security Digest** — pulls AWS/Azure security alerts each morning and summarizes into a short daily briefing. Personal productivity tool — easy to describe in an interview as "I built this for myself and use it daily," which lands better than a toy demo.
6. **Multi-Agent Incident Response Assistant** — a LangGraph-based extension of the self-heal runbook concept from your Nimbus IDP capstone. Most ambitious of the six — only attempt this once one of the simpler ones is working.

**Recommendation:** Start with #2 (IaC Security Review Agent) or #4 (CI/CD Failure Summarizer) — both are small, directly reuse tools you already know (Checkov/Trivy/GitHub Actions), and produce something you can demo in under 2 minutes.

---

## Daily-Use Fluency: Claude Code / Codex / Gemini

You don't need to master all three — you need working fluency with one and comparative awareness of the others.

- **Claude Code** (your current daily tool) — go deeper here: agentic coding workflows, MCP server integration, using it for real security scripting tasks, not just code generation.
- **Codex** — enough hands-on time to speak to how it differs in practice (sandboxing approach, repo-context handling) — a few sessions, not a parallel daily driver.
- **Gemini CLI / agentic IDE tools** — conceptual fluency is enough; you already evaluated and passed on Antigravity for data-boundary reasons, which is itself a good interview answer about agent security judgment.

---

## Minimum Viable Parallel Plan

1. Finish the **Observability + Security** module of your 10-component curriculum first — most directly useful in a security interview.
2. Build **one** agent use case end-to-end from the list above (recommend #2 or #4).
3. Take the **Oracle Agentic AI Foundations Associate** exam when convenient — free, low-effort credibility.
4. Keep the LangGraph project and personal chatbot alive at whatever pace fits — a working half-built repo is still a valid interview artifact.

---

## The 60-Second Interview Pitch (fill in once your agent is built)

*"I'm not an AI engineer, but I use agentic tools daily — Claude Code for \[specific task\] — and I built a small agent that \[what it does, e.g., 'reviews Terraform changes against our Checkov/Trivy policies and drafts the remediation notes'\]. What I think about most is the security side of agents themselves: scoping what tools an agent can call, and the new attack surface that creates — which is directly relevant to \[Cloud Security / DevSecOps\] work."*

---

## Frameworks, Tools & Core Components Reference (Open-Source First)

*This section is the technical spine of the doc — one recommended open-source pick per component of your 10-part curriculum, plus how to use your actual API keys (Groq, Gemini, OpenRouter) against each. Treat this as the thing you build from, not just read.*

### The 10 Core Components — Mapped to Concrete Tools

| # | Component | Recommended Open-Source Tool | Notes |
| --- | --- | --- | --- |
| 1 | **LLM Core** | Groq (Llama/Kimi/GPT-OSS models) + Gemini + OpenRouter | Groq = fastest inference, best for tight agent loops (low latency matters once an agent makes many sequential calls). Gemini = largest free-tier context window, good for RAG-heavy or document-reasoning agents. OpenRouter = model variety/fallback — use when you want to A/B a task across models without juggling separate SDKs. |
| 2 | **Memory** | **Mem0** (open source, purpose-built agent memory) or a plain SQLite table if you want to keep it simple | You already have SQLite session persistence in your personal chatbot — that's valid short-term memory. Mem0 adds long-term, queryable memory across sessions when you're ready to go deeper. |
| 3 | **Embeddings** | **sentence-transformers** (fully open source, runs locally on your GTX 1650 Ti) | No API cost, no key needed. `all-MiniLM-L6-v2` is the standard lightweight starting model. |
| 4 | **RAG** | **LlamaIndex** (RAG-first) or LangChain's retriever abstractions | LlamaIndex is purpose-built for RAG and has a gentler learning curve for this one component specifically than LangChain's broader surface. |
| 5 | **Tools (function/tool-calling)** | Native tool-calling in Groq/Gemini APIs — no extra framework needed to learn the concept | Build one tool-calling example by hand before reaching for a framework — understanding the raw request/response loop (model asks for a tool → you execute → you return result) makes every framework after this trivial to understand. |
| 6 | **MCP (Model Context Protocol)** | Official **MCP Python SDK** (open source, Anthropic-originated but now an open standard) | You're already a daily user of MCP via Claude Code — building one simple MCP server (e.g., wrapping a Checkov scan as an MCP tool) is one of the highest-leverage things you can build for your domain story. |
| 7 | **Single Agent** | **ReAct pattern**, hand-built first, then via LangGraph's prebuilt `create_react_agent` | Build it from scratch once (a loop: think → act → observe → repeat) so you understand what the framework is abstracting away. |
| 8 | **Multi-Agent** | **LangGraph** (you're already using this) | For your use cases, LangGraph's graph-based control (explicit state, explicit edges) is a better fit than CrewAI's role-based abstraction — security/automation workflows tend to need precise control flow, not just "agents chatting." Stick with LangGraph rather than adding CrewAI as a second framework. |
| 9 | **LangGraph (as its own line item in your curriculum)** | Already chosen — keep building your security-focused project here | This is correctly both the multi-agent framework AND the orchestration layer for your IaC Review Agent / CI-CD Summarizer builds from the main track above. |
| 10 | **Observability + Security** | **Langfuse** (open source, self-hostable) for tracing/observability; manual threat-modeling checklist for security | Langfuse is the open-source alternative to LangSmith — lets you see every step an agent took, which is exactly the "explain what the agent did and why" skill that interviews probe for. |

**Bonus component you mentioned — Web Grounding:** use **Tavily's free tier** (built for LLM agents specifically, cleaner output than raw search APIs) or **DuckDuckGo's free/unofficial API** if you want a zero-signup option. Both are lightweight additions to a ReAct-style agent's tool list.

---

### Framework Landscape — Why LangGraph Stays Your Primary

You don't need to learn multiple competing frameworks. Here's the honest comparison so you know *why* you're not adding the others, not just that you aren't:

- **LangGraph** (your pick) — explicit graph/state control, best fit for workflows that need precise, auditable steps — which is exactly what security/compliance agent use cases demand.
- **CrewAI** — simpler mental model ("roles" and "crews") but less control over exact execution order; good for brainstorming-style multi-agent tasks, weaker fit for your domain.
- **AutoGen** (Microsoft) — strong for conversational multi-agent patterns; more relevant if you end up in a Microsoft-heavy shop, but not worth the extra learning curve right now.
- **LlamaIndex** — not a competitor to LangGraph; it's your RAG layer, used *inside* a LangGraph agent when the agent needs to query documents.

**Rule:** LangGraph for orchestration, LlamaIndex for RAG when needed, nothing else added unless a specific job posting names it.

---

### Using Your Three API Keys Deliberately

| Key | Best use in practice |
| --- | --- |
| **Groq** | Default for agent loops and anything latency-sensitive — fast enough that a multi-step agent doesn't feel sluggish during a demo |
| **Gemini** | Large-context tasks — e.g., feeding an entire Terraform repo or a long CI/CD log into context without chunking |
| **OpenRouter** | Model comparison/fallback — use it when you want to test the same prompt across 2–3 models to see which handles your specific domain task (e.g., Rego generation) best, or as a backup when one provider rate-limits you |

---

### Open-Source Priority List (in case any tool choice above needs re-deciding later)

When a new tool tempts you, default to the open-source option unless a specific employer's stack requires otherwise:

- Orchestration: LangGraph
- RAG: LlamaIndex
- Embeddings: sentence-transformers (local, free)
- Memory: Mem0
- Observability: Langfuse
- Vector store (if/when needed): **Chroma** or **Qdrant** — both open source, both simple to self-host; pick Chroma first for simplicity, move to Qdrant only if you need production-grade scaling later
- Web grounding: Tavily (free tier) or DuckDuckGo

This list is deliberately short. The discipline that worked for your Cloud Security/DevSecOps toolkit applies here too: one tool per role, nothing added until a real need forces it.

---

## Closing the Gap — What Was Missing for True Intermediate Readiness

*These four were genuinely absent, not cosmetic additions. With these, this doc is complete for intermediate agent-development skill.*

### 1. Evaluation & Testing (distinct from Observability)

Observability (Langfuse) shows you *what an agent did*. Evaluation tells you *whether it was actually good*, and whether a change broke something.

- **Promptfoo** (open source) — systematic prompt/output testing, regression-style, good first tool
- **Ragas** (open source) — specifically for evaluating RAG pipeline quality (retrieval relevance, answer faithfulness) — use this once your RAG component is built
- Minimum habit: before calling any agent "done," write 5–10 test inputs with expected outcomes and check them every time you change the prompt or logic

### 2. Agent Security — Concrete Tools (not just the concept)

This is where your Cloud Security background should make you go deeper than most candidates, not stop at "I understand prompt injection is a risk."

- **Llama Guard** (Meta, open source) — a model specifically for classifying unsafe inputs/outputs; cheap to experiment with via Groq
- **NeMo Guardrails** (NVIDIA, open source) — programmable guardrails around what an agent can say or do
- Concrete practice: for any agent with tool access, write down — on paper, before building — exactly what that tool is allowed to do and what happens if the model tries to misuse it. This single habit is the actual interview-worthy skill, more than naming a tool.

### 3. Agent Design Patterns Beyond ReAct

ReAct (think → act → observe → repeat) is the entry-level pattern. Two more worth knowing:

- **Reflection** — the agent critiques its own output and retries before returning a final answer. Good fit for your IaC Review Agent (draft remediation → self-check against the original findings → revise).
- **Plan-and-Execute** — the agent plans the full set of steps up front, then executes them, rather than deciding one step at a time. Better fit for multi-step tasks like your CI/CD Failure Summarizer when a failure has multiple root causes.

### 4. Structured Output / Schema Validation

The unglamorous glue that separates a reliable agent from a flaky demo.

- **Pydantic** (open source, Python-native) — define the exact shape of what the agent must return (e.g., a Rego rule explanation as `{rule_name, risk_level, explanation, suggested_fix}`), and validate every response against it
- Both Groq and Gemini support structured/JSON-mode output natively — use that mode by default rather than parsing free text with regex

---

**Revised rating:** with these four added, this doc now covers the real floor for intermediate agent-development skill — not just daily-use fluency. Build order stays the same (one use case first), but weave evaluation and structured output into that same build from the start rather than treating them as a later add-on.

# Saurabh Gangrade — Interview & Profile Knowledge Base

*Cloud Security | Cloud Automation | DevSecOps — with Agentic AI as a parallel track*

This is your living reference: the 10 use cases you'll tell in interviews, the tools that back up each area on your resume, and a non-negotiable-but-non-blocking plan for Agentic AI/LLM literacy. Fill in the bracketed numbers with real metrics before each interview cycle — specific numbers are what turn a "story" into a "use case."

---

## Section 1 — 10 STAR Use Cases

Each one should be tellable in under 5 minutes. Situation + Task in 30 seconds, Action is the bulk, Result closes it with a number.

### 1. Self-Service Cloud Provisioning Automation (Siemens Healthineers)

- **Situation:** Cloud resource requests came through a ServiceNow self-service catalog but still needed manual tracking and follow-up across AWS and Azure.
- **Task:** Build event-driven automation so provisioning happened without manual intervention.
- **Action:** Designed and built backend REST APIs and automation triggered by ServiceNow requests; used AWS Step Functions and Azure Logic Apps for sequential workflows (account creation, golden image distribution, tag sync).
- **Result:** 40% reduction in manual tracking of cloud resources. *(Add: volume of requests/month, team size affected, time saved per request.)*

### 2. Policy-as-Code Library Across Three Clouds (Randstad/CVS)

- **Situation:** IaC security reviews were manual and inconsistent across AWS, Azure, and GCP Terraform code.
- **Task:** Codify security/compliance guardrails so violations get caught before deployment.
- **Action:** Authored \~100 OPA/Rego rules across all three clouds, validated with Conftest, and mapped complementary coverage with KICS and Checkov.
- **Result:** *(Add: # of violations caught pre-deploy, # of pipelines/teams using the rules, time-to-detect improvement.)*

### 3. CI/CD Pipeline Automation with GitHub Actions

- **Situation:** Infra and policy checks needed to run automatically on every change, not as a manual gate.
- **Task:** Build reusable, enforceable pipelines.
- **Action:** Built 10 GitHub Actions workflows integrating Terraform validation and policy-as-code checks.
- **Result:** *(Add: build time saved, # of failed-deploys prevented, reusability across repos.)*

### 4. IAM Access Key Rotation & MFA Enforcement at Scale (TCS)

- **Situation:** Client's AWS accounts had inconsistent IAM hygiene — stale keys, missing MFA.
- **Task:** Automate enforcement instead of relying on manual audits.
- **Action:** Built AWS Lambda functions for IAM user access key rotation, role/policy distribution, and MFA enforcement across multiple AWS accounts.
- **Result:** *(Add: # of accounts covered, reduction in audit findings, time saved vs manual review.)*

### 5. Patch Automation via Azure DevOps + AWS SSM

- **Situation:** Patching across many EC2 instances (internal + customer accounts) was manual and slow.
- **Task:** Centralize and automate patch delivery.
- **Action:** Designed Azure DevOps pipelines that triggered AWS SSM Run Command for software/patch deployment at scale.
- **Result:** *(Add: # of instances patched per cycle, reduction in patch cycle time.)*

### 6. Multi-Cloud Resource Provisioning via ServiceNow + GCP

- **Situation:** A Dutch HR client needed GCP resources (projects, IAM, VMs, storage) provisioned on demand from ServiceNow requests.
- **Task:** Remove manual GCP console work from the fulfillment loop.
- **Action:** Built Flask REST APIs in Python that consumed ServiceNow requests and used the GCP Python SDK/API to provision resources automatically.
- **Result:** *(Add: # of requests automated/month, turnaround time before vs after.)*

### 7. Nimbus IDP Capstone — End-to-End Platform Engineering Design

- **Situation:** Randstad Digital's AI Skilling Initiative required a full internal developer platform design, not just a point solution.
- **Task:** Design a golden-path platform spanning CI/CD, policy, AIOps, and FinOps.
- **Action:** Authored all 7 deliverables (A–G): IDP blueprint with golden path, CI/CD pipeline design with rollback strategy, AIOps detection rules, a self-heal runbook (INC-417), an OPA/Rego policy-as-code pack with unit tests, a FinOps optimization pack, and a governance report with a traceability matrix and Go/No-Go decision. Closed 6 evaluator-identified gaps including a global circuit breaker and region-aware policy.
- **Result:** Full capstone design completed and defensible against evaluator scrutiny — demonstrates platform-level thinking beyond individual automations. *(Add: evaluator score/feedback once finalized with Santhosh.)*

### 8. Microsoft Security Operations Depth (SC-500 Prep)

- **Situation:** Needed to formalize security-analyst-level knowledge (Defender, Sentinel, identity protection) to back up hands-on Azure security work with a credential.
- **Task:** Pass SC-500 under a hard, non-reschedulable exam date.
- **Action:** Built a structured 10-day study plan (playlists → daily practice tests → revision) and a personal SC-500 study guide.
- **Result:** *(Add: exam outcome/score once available.)*

### 9. Terraform IaC Module Authoring for Secure Infrastructure

- **Situation:** Infrastructure needed to be reproducible and security-reviewed, not hand-built per environment.
- **Task:** Build reusable, policy-compliant Terraform modules.
- **Action:** Wrote Terraform templates and custom modules enabling IaC-driven infrastructure and serverless deployment, feeding into the OPA/Rego policy checks above.
- **Result:** *(Add: # of modules in use, environments covered, Terraform Associate cert date once earned.)*

### 10. Self-Initiated Agentic AI / LLM Build (Security-of-AI-Systems Angle)

- **Situation:** Security and DevOps roles increasingly expect at least literacy in how AI/LLM systems are built and secured, even outside AI-engineering roles.
- **Task:** Build hands-on familiarity without pretending to be an AI engineer.
- **Action:** Built a personal local LLM dev stack (Ollama, Groq, Google AI Studio free tiers), exploring MCP, RAG, and a LangGraph-based security-focused project; building a personal Claude-API chatbot with session persistence.
- **Result:** Positions you to speak credibly about AI-system security considerations (data boundary, tool access, agent permissions) in interviews — a differentiator noted as rare in current postings. *(Add: anything concrete shipped — e.g. chatbot demo, LangGraph repo link.)*

---

## Section 2 — Prime Tools & Technologies by Area

### Cloud Security

- Policy-as-Code: **OPA/Rego, Conftest, KICS, Checkov** (your core differentiator)
- IaC: **Terraform**
- Cloud-native security: Azure security tooling (hands-on), AWS IAM (specifics — asymmetry to close)
- Gaps to close (from your market research): **SAST (SonarQube)**, **DAST basics**, **SCA (Snyk/Trivy)**, **CSPM (Wiz, AWS Config, GuardDuty)**
- Certification: **SC-500** (Microsoft Security Operations Analyst)

### Cloud Automation

- **AWS:** EC2, VPC, SSM, DynamoDB, SNS, SQS, API Gateway, IAM, Lambda, Step Functions
- **Azure:** Function Apps, Storage, Logic Apps, CosmosDB, Azure VM
- **GCP:** IAM, Cloud Storage, Cloud Run, Cloud Functions, Pub/Sub, Cloud Build, Firestore
- **Scripting/APIs:** Python (Flask REST APIs), Bash

### DevSecOps

- **CI/CD:** Azure DevOps, GitHub Actions
- **Containers:** Docker, Kubernetes (basics now — target: Pod Security Standards, RBAC, network policies, admission control via OPA/Kyverno)
- **IaC:** Terraform (target cert: Terraform Associate)
- **Rising trend to watch:** GitOps/ArgoCD
- **Version control:** Git

---

## Section 3 — Agentic AI / LLM: Intermediate Track (Parallel, Non-Blocking)

**Ground rule:** this track never takes a weekday evening or a weekend morning that was allocated to cert prep or interview practice. It runs in the leftover slots — commute audio, late-night 20-minute blocks, or a single weekend session. The moment it competes with job-search time, job-search wins.

**What you've already built toward this (don't restart — compound on it):**

- Local AI dev stack: Ollama (qwen3:4b, phi4-mini), Groq + Google AI Studio free tiers
- Working through the 10 core Agentic AI components (LLM Core, Memory, Embeddings, RAG, Tools, MCP, Single Agent, Multi-Agent, LangGraph, Observability+Security) — you're already mid-curriculum
- A security-focused LangGraph project in progress
- A personal Claude-API chatbot build (Streamlit + FastAPI, session persistence)
- Oracle Agentic AI Foundations Associate — free, no deadline pressure, a credible low-cost proof point

**Intermediate target (not expert):** be able to explain, in an interview, how an agent's tool access, memory, and permissions create new attack surface — and point to one thing you built as proof. That's it. You do not need to ship a polished product.

**Minimum viable parallel plan:**

1. Finish the "Observability + Security" module of your 10-component curriculum first — it's the one most directly useful in a security interview.
2. Get the Oracle Agentic AI Foundations Associate cert when convenient — free, low-effort credibility.
3. Keep the LangGraph security project and chatbot alive at whatever pace fits — a half-built repo you can describe is still a valid interview artifact.

---

## Section 4 — How to Use This Document

- Before each interview cycle, revisit Section 1 and fill in every bracketed metric — recruiters and panels remember numbers, not adjectives.
- Section 2 is your resume/skills-section checklist — cross-check against each JD you apply to.
- Section 3 stays capped at "intermediate, with one artifact to point to" until the job search is settled.

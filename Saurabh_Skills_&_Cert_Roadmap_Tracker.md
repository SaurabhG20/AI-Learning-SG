# Saurabh — Skills & Cert Roadmap Tracker

*Cloud Security | Cloud Automation | DevSecOps — Nov 2026 onward*

Check items off as you go. This is meant to be updated weekly, not read once.

---

## Current Priorities (in order)

- [ ] Terraform Associate (003) — certification
- [ ] GitHub Actions certification
- [ ] SAST hands-on: SonarQube
- [ ] Kubernetes security depth (RBAC, Pod Security Standards, network policies, admission control)
- [ ] AWS IAM specifics (policies, SCPs) — closing the Azure-vs-AWS asymmetry
- [ ] CSPM exposure: Wiz / AWS Config / GuardDuty (at least conceptual fluency)
- [ ] DAST basics (conceptual fluency, one tool touched)
- [ ] SCA: Snyk or Trivy (one scan run end-to-end)
- [ ] Resume updated with mentoring/leadership language + quantified use cases from the Knowledge Base doc

---

## Tools & Technologies Checklist by Area

### Cloud Security (your core differentiator)

- [x] OPA/Rego — established (100 rules across AWS/Azure/GCP)
- [x] Conftest — established
- [x] KICS — established
- [x] Checkov — established
- [ ] SonarQube (SAST) — gap, highest-frequency in postings
- [ ] Snyk or Trivy (SCA)
- [ ] DAST basics (any tool — OWASP ZAP is a reasonable free choice)
- [ ] Wiz / AWS Config / GuardDuty (CSPM concepts)
- [ ] SC-500 scope tools: Microsoft Defender, Sentinel, identity protection (reinforce post-exam)

### Cloud Automation

- [x] AWS: EC2, VPC, SSM, DynamoDB, SNS, SQS, API Gateway, IAM, Lambda, Step Functions — established
- [x] Azure: Function Apps, Storage, Logic Apps, CosmosDB, VM — established
- [x] GCP: IAM, Storage, Cloud Run, Cloud Functions, Pub/Sub, Cloud Build, Firestore — established
- [x] Python (Flask REST APIs), Bash — established
- [ ] Refresh: pick one AWS automation pattern you haven't touched in 1–2 years and rebuild it quickly to shake off rust

### DevSecOps

- [x] Git, Azure DevOps, GitHub Actions (10 workflows built) — established
- [x] Terraform templates/modules — established
- [ ] Terraform Associate cert — in progress
- [ ] Docker — hands-on refresh
- [ ] Kubernetes — go from "basics" to security-focused depth
- [ ] GitOps/ArgoCD — rising trend, at least conceptual fluency

---

## Weekly Plan (adjust dates as weeks slip — that's expected with a newborn at home)

**Week of Nov 17:**

- [ ] Terraform Associate: finish core modules 1–3
- [ ] SonarQube: install, run against one personal/sample repo, fix 3+ findings
- [ ] Draft 2 STAR stories from the Knowledge Base doc with real numbers filled in

**Week of Nov 24:**

- [ ] Terraform Associate: modules 4–6 + first practice test
- [ ] Kubernetes: RBAC + Pod Security Standards (read + one hands-on exercise)
- [ ] Draft 2 more STAR stories

**Week of Dec 1:**

- [ ] Terraform Associate: remaining modules + 2nd practice test
- [ ] AWS IAM: policies + SCPs hands-on in a sandbox account
- [ ] Resume pass: fold in mentoring/leadership language

**Week of Dec 8:**

- [ ] Terraform Associate: final revision + schedule/take exam
- [ ] Kubernetes: network policies + how OPA/Kyverno plug into admission control
- [ ] Draft remaining STAR stories; all 10 should have real numbers by end of this week

**Week of Dec 15:**

- [ ] GitHub Actions certification: prep + exam
- [ ] CSPM + DAST + SCA: one focused session each (conceptual fluency, not mastery)
- [ ] Mock interview pass using the 10 STAR stories (self-recorded or with a peer)

**Week of Dec 22 onward:**

- [ ] Buffer week — holidays, newborn, slippage absorption. Nothing new started here.
- [ ] Resume finalized and circulating
- [ ] Begin active interview outreach if not already underway

---

## How to Use This Tracker

- Check boxes off as you complete them — this doc persists, so progress is visible at a glance.
- If a week slips, don't rewrite the whole plan — just shift the unchecked items to the next week's block.
- Revisit the **Current Priorities** list monthly; drop items that stop appearing in job postings, add any new recurring gap you notice.

---

## Expected Roles & Responsibilities — 2026 Market Snapshot

Pulled from current (2026) postings for each title. Use this to align your resume bullets and to rehearse "what will I actually be doing" answers in interviews.

### Cloud Security Engineer

- Design, implement, and maintain secure cloud architectures across AWS/Azure/GCP
- Own IAM architecture: identity design, access reviews, least-privilege enforcement
- Build detection pipelines and integrate security telemetry into monitoring/SIEM platforms
- Implement policy-as-code to enforce secure configurations at scale (your strongest overlap — lead with this)
- Manage CSPM (Cloud Security Posture Management) and CWPP (Cloud Workload Protection Platform) tooling
- Perform cloud security architecture reviews against industry best practices
- Cloud security operations, incident response, and vulnerability management workflows
- Senior-tier roles add: mentoring/leading other engineers, owning the fix (not just finding it) — be ready to speak to ownership, not just detection
- Relevant certs recognized in postings: CCSP, CISSP, AWS/Azure security specialties (your SC-500 fits this bucket)

### Cloud Automation Engineer

- Design and develop automated solutions for cloud infrastructure — scripts/code to provision and configure resources
- Build and maintain Infrastructure-as-Code (Terraform, CDK, or equivalent)
- Collaborate with IT/dev teams to optimize cloud workflows and deployment automation
- Monitor and troubleshoot automated systems for efficient operation
- Increasingly expected: security-first automation (secure-by-default templates) and cost/sustainability awareness in automation design
- Provide technical support/training to other team members on automation tooling — another mentoring signal to build into your story

### DevSecOps Engineer

- Design, implement, and maintain secure CI/CD pipelines that integrate security across the SDLC
- Own the security tooling that runs automatically on every pull request and pipeline trigger (SAST/DAST/SCA gates)
- Integrate security controls and best practices into the development lifecycle without creating developer friction ("make security frictionless enough that developers actually use it")
- Hands-on CI/CD tooling: GitHub Actions, Jenkins, GitLab CI, or equivalent
- Strong scripting/automation, especially around IaC tools
- Role is evolving toward policy-as-code and AI-assisted threat detection (Checkov, Falco, and similar tools reshaping daily workflows) — this trend plays directly to your existing OPA/Rego depth
- Senior/staff-tier postings expect ownership of the full pipeline architecture plus cross-team collaboration with security, compliance, and dev stakeholders

### What This Means for Your Resume

- Lead with policy-as-code (OPA/Rego/Conftest/KICS/Checkov) across all three titles — it's explicitly named as a differentiator and a rising expectation in DevSecOps postings specifically.
- Add IAM ownership language (not just "worked with IAM" — "owned access key rotation and MFA enforcement across N accounts").
- Add a line on CSPM/CWPP exposure once you've closed that gap (see Current Priorities in this tracker).
- Senior-tier postings across all three titles expect mentoring/leadership language — fold in anything you've done to guide juniors or set standards, even informally.

---

## Priority Stack by Vertical

*Python, Terraform, GitHub Actions, OPA/Rego, Docker, Wiz/Trivy/Checkov, AWS, Azure — organized so you know exactly what to go deep on for each target track.*

### Cloud Security — Top 5 to know

1. **OPA/Rego** — write policies that map to a real framework (CIS Benchmarks, NIST), not just syntax. Be able to explain one rule end-to-end in an interview.
2. **Checkov** — scanning Terraform pre-deploy; understand baselines/suppressions and why a finding gets accepted vs. blocked.
3. **Trivy** — container + IaC vulnerability scanning, SBOM generation; run it against one image and one Terraform repo.
4. **AWS IAM** — least-privilege policy design, SCPs, cross-account roles (your stated gap — prioritize this).
5. **Azure security** — Defender for Cloud, Azure Policy, RBAC (your existing strength — keep it sharp, don't let AWS catch-up eat this time).

### Cloud Automation — Top 5 to know

1. **Terraform** — modules, state management, workspaces; be ready to describe one module you built and why.
2. **Python** — boto3 / Azure SDK scripting for automation Terraform can't express (event-driven logic, custom integrations) — this is what separates "writes HCL" from "automation engineer."
3. **AWS** — core automation services: Lambda, Step Functions, EventBridge (you have this — keep examples fresh).
4. **Azure** — Logic Apps, Function Apps, and how ARM/Bicep coexists with Terraform in mixed environments.
5. **GitHub Actions** — triggering automation on events, reusable/composite workflows for scale.

### DevSecOps — Top 5 to know

1. **GitHub Actions** — a full pipeline with security gates built in (SAST + SCA + policy check), and what happens when a gate fails — block vs. warn vs. override.
2. **Docker** — secure image builds (multi-stage, non-root user) with a scan step wired into the pipeline.
3. **OPA/Rego** — as an admission-control / pipeline policy gate, not just a standalone scan — know how it plugs into CI, not only how to write the rule.
4. **Checkov + Trivy** — as pipeline steps with fail-the-build thresholds; be able to explain how you'd tune severity thresholds to avoid alert fatigue.
5. **Terraform** — as the thing the pipeline deploys, plus basic drift detection awareness.

### How to use this

For each item, the bar is: *could I explain this for 60 seconds with a concrete example, and answer one follow-up question?* That's "interview-ready" — you do not need expert depth on all 8 tools, you need confident depth on the 4–5 that map to the track you're interviewing for.

---

## Minimal Toolkit — One Tool Per Category

*The no-sprawl version: one pick per category, covering Cloud Security, Cloud Automation, and DevSecOps together. Don't add a second tool in any row unless a specific JD names it.*

| Category | Pick | Why this one |
| --- | --- | --- |
| Scripting | Python + Bash/Linux | Non-negotiable baseline under every automation story |
| IaC | Terraform | Already established; cloud-agnostic; most-asked across all 3 tracks |
| Policy-as-Code | OPA/Rego | Deepest existing skill — no need for a second policy engine (skip Kyverno/Sentinel) |
| CI/CD | GitHub Actions | Already established — skip Jenkins/GitLab CI unless a specific JD asks |
| Containers | Docker | Base layer everything else scans or deploys |
| IaC Scanning | Checkov | Already established — covers the same ground as KICS/tfsec, no need for both |
| SCA / Container Scanning | Trivy | One scanner covers images + IaC — skip Snyk as redundant |
| CSPM / CNAPP | **Wiz** (stated gap — top priority to learn) | Shows up most in researched postings; gentler learning curve; "attack path" visualization is the single most interview-worthy concept. Concepts transfer to Prisma Cloud almost 1:1 if a specific employer uses that instead. |
| Cloud Platforms | AWS + Azure | Azure = existing strength; AWS = stated asymmetry to close. GCP not worth adding right now — it isn't pulling weight in target postings. |

**Rule going forward:** before adding any new tool to this list, check whether it's replacing something above or just duplicating a category — if it duplicates, skip it.

### Added Categories — Closing the Bare-Minimum Floor

*These were missing from the table above. With these added, this is the real floor — nothing below this is safe to skip for Cloud Security / Cloud Automation / DevSecOps interviews.*

| Category | Pick | Why it belongs here |
| --- | --- | --- |
| Kubernetes Security | RBAC + Pod Security Standards + Network Policies | Already flagged as a tracker gap; #2 most-cited gap in your own market research after SAST |
| Secrets Management | HashiCorp Vault *or* cloud-native (AWS Secrets Manager / Azure Key Vault) | Near-universal interview question — how secrets stay out of env vars and repos |
| Secrets Scanning | Gitleaks *or* TruffleHog | Pipeline-side partner to Secrets Management — plugs directly into the GitHub Actions row above |
| Observability / Logging | Splunk (already real experience — resurface, don't relearn) | "How do you know something went wrong" is assumed baseline in both Cloud Security and DevSecOps |
| Identity & Access Management (IAM) | AWS IAM + Azure RBAC (least privilege, SCPs) | Distinct and critical enough across all three tracks to stand on its own, not buried under Cloud Platforms |
| Cloud Networking Security | VPC/NSG, security groups, firewall rules | Foundational knowledge tested in nearly every Cloud Security interview; was missing entirely until now |

**Deliberately still excluded, even at this floor:** DAST (web-app-focused, lower relevance to these 3 tracks), a second CSPM tool (Wiz is enough), GCP (not pulling weight in target postings), a second CI/CD system beyond GitHub Actions.

### Final Addition — DevSecOps-Specific Gap

*This was already flagged as the #1 market gap in your earlier Naukri/LinkedIn research and sits in Current Priorities above, but never got its own row in this toolkit. Fixing that.*

| Category | Pick | Why it belongs here |
| --- | --- | --- |
| SAST (Static Application Security Testing) | SonarQube | Scans application source code logic itself — distinct from everything else on this list, which scans infra (Checkov/KICS), containers (Trivy), or dependencies (Trivy). #1 most-frequent gap in your own market research. |
| Supply Chain Security | SBOM (via Trivy, already have it) + image signing awareness (Cosign/Sigstore — concept only, not a new tool) | Recurring 2026 DevSecOps interview topic: "how do you know this artifact wasn't tampered with between build and deploy." No new tool to learn — just the concept layered on Trivy. |

With these two, the floor is complete across all three tracks. Nothing further should be added — nothing more deep now, the list is closed for execution.

---

## Observability — Expanded (Confirmed Gap Check)

*Splunk alone was listed earlier but doesn't cover cloud-native observability, which matters for all three tracks — Cloud Security needs it for detection, Cloud Automation needs it for monitoring automated systems, DevSecOps needs it for pipeline/runtime visibility.*

| Layer | Pick | Why |
| --- | --- | --- |
| Cloud-native monitoring | **AWS CloudWatch + Azure Monitor** | You already touch these as part of AWS/Azure — explicit awareness of metrics, alarms, and log groups/Log Analytics is assumed baseline, not optional |
| Enterprise logging/SIEM | **Splunk** (already real experience) | Keep as-is — no change needed, just resurface it in interviews |
| Open-source alternative (good to *know of*, not required to deploy) | **Prometheus + Grafana** | Common in Kubernetes-heavy environments; conceptual familiarity ("metrics scraping + dashboards") is enough — don't stand up a full stack just for this |

With this, Observability is fully covered across all three tracks. **This closes the toolkit — no further additions.**

---

## Status: Locked as Source of Truth (as of this session)

All three documents — this Roadmap Tracker, the Knowledge Base, and the Agentic AI Intermediate Track — are now treated as the stable reference set. Update only when something genuinely changes (a new JD gap discovered, a cert passed, an interview lesson learned) — not for scope creep. From here, the work is execution: fill in STAR story numbers, follow the weekly plan, build the one agent use case, and go into interviews — improving the stories after each one rather than adding more to prepare.

---

## Correction — IaC Security & Kubernetes Security Rows Updated

*This was discussed earlier but never actually written into the tables above. Corrected here — treat these as the final versions of those two rows.*

| Category | Final Pick | Why grouped this way |
| --- | --- | --- |
| **IaC Security** (supersedes the earlier "IaC Scanning: Checkov" row) | **OPA/Rego + Conftest + KICS + Checkov** | OPA/Rego + Conftest are one skill shown two ways (you write the policy in Rego, Conftest runs it in the pipeline). KICS + Checkov are two genuinely separate scanners with different misconfig coverage — running both and cross-checking is a mature, intentional practice, not redundant tool collection. All four together = one coherent "IaC Security" category. |
| **Kubernetes Security** (supersedes the earlier "RBAC + Pod Security Standards + Network Policies" row) | **RBAC + Pod Security Standards + Network Policies + OPA/Gatekeeper (or Kyverno) for admission control** | The first three are native K8s controls (what you configure). OPA/Gatekeeper or Kyverno is the policy-enforcement layer at admission time — and since you already know OPA/Rego, this isn't new learning, it's the same skill applied to a new surface. |

No other rows change. This is the final, locked version of these two categories.

---

## System Design, System Thinking & Cloud Architecture

\*Not a 4th track — a reframing layer on top of the existing three. At 13 years, this is the round where a strong mid-level answer and a strong senior answer visibly diverge: a mid-level answer names services; a senior answer reasons about trade-offs, failure modes, and blast radius. This is expected at your level, and you already have real material for it — it mostly needs to be reframed and practiced, not learned from zero.

### Core Concepts to Know (in priority order)

1. **Defense-in-Depth** — layered controls (network, IAM, data, monitoring) where no single failure causes full compromise
2. **Zero Trust** — "never trust, always verify"; know the core components: policy engine, policy enforcement points, continuous verification
3. **Threat Modeling** — STRIDE (Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation of Privilege) as the practical starting framework; PASTA as the deeper alternative if asked
4. **Control Framework Mapping** — be able to name which control framework governs which decision: NIST CSF / CIS Controls / ISO 27001 / CSA CCM — you don't need to memorize all of them, just know they exist and roughly what each governs
5. **Cloud Well-Architected Frameworks (Security Pillar)** — AWS, Azure, and GCP each publish one; read the Security Pillar of whichever cloud a specific employer uses most

### Structured Approach for Any System Design Prompt

Use this sequence every time, out loud, even in practice:

1. **Requirements gathering** — clarify scope, scale, compliance constraints before designing anything (don't skip this — it's explicitly scored)
2. **High-level architecture** — draw the major components and data flow
3. **Component deep-dive** — go deep on 1–2 components the interviewer probes (usually IAM, data flow, or logging)
4. **Trade-off analysis** — this is weighted heaviest at senior level; always state what you gave up for what you gained (e.g., "centralized logging adds latency and a single point of failure, but gives unified detection")

### Practice Prompts — Tailored to Your Domain

- Design a secure CI/CD pipeline with policy-as-code gates for a multi-cloud environment
- Design IAM/access control for a distributed system spanning AWS and Azure
- Design a centralized security logging/detection pipeline for a multi-account cloud environment
- Design secrets management for a Kubernetes-based deployment
- Design zero-trust network segmentation for a hybrid (on-prem + cloud) environment
- Design a self-healing incident response system (you've effectively already done this in the Nimbus IDP capstone — practice narrating it as a system design answer, not just a completed deliverable)

### Reuse What You Already Have — Don't Start From Zero

- **Nimbus IDP Capstone** is real system design work: golden path, CI/CD rollback strategy, circuit breaker, region-aware policy, self-heal runbook. Re-practice narrating it using the 4-step structure above (requirements → architecture → deep-dive → trade-offs) instead of as a finished-deliverable summary.
- **2–3 of your existing STAR stories** (the Policy-as-Code library, the IAM automation, the multi-cloud provisioning) can each be re-told as a system design narrative with one added trade-off statement.

### Free Resources (no new paid courses needed)

- AWS Well-Architected Framework — Security Pillar (free, official docs)
- Azure Well-Architected Framework — Security (free, official docs)
- Google Cloud Well-Architected Framework — Security, Privacy & Compliance pillar (free, official docs)
- NIST SP 800-207 (Zero Trust Architecture) — free PDF, the primary reference everyone cites
- OWASP Top 10 — free, standard reference for application-layer threats

### How This Fits Your 30-Day Window

This does not get its own weekly block. Fold it in exactly twice:

- Once, read one cloud's Well-Architected Security Pillar end-to-end (1–2 hours, one sitting)
- Once, re-practice your Nimbus capstone and 2 STAR stories using the 4-step structure above, out loud, timed

That's the entire addition — reframing existing strength, not new study volume.

---

## Correction — System Design/Architecture Is Core, Not a Sprint Add-On

*Supersedes the "How This Fits Your 30-Day Window" framing above. At 13 years, System Design, System Thinking, and Cloud Architecture are not optional extras scoped to two sittings — they are a standing, ongoing part of your skillset, on equal footing with Terraform, OPA/Rego, and the rest of your core stack. The 30-day window is for cert/interview-readiness; this is for your profile and seniority itself, and continues regardless of that window.*

### Treat as a Standing Pillar (ongoing, not time-boxed)

Add this as a permanent line in your **Current Priorities** and **Tools & Technologies Checklist** above, alongside Terraform/OPA/Docker/etc. — not a one-time reframing exercise:

- [ ] Defense-in-Depth — fluent, can apply to a novel scenario, not just define
- [ ] Zero Trust — fluent in components (policy engine, enforcement points, continuous verification), can design one from scratch
- [ ] Threat Modeling (STRIDE at minimum, PASTA as stretch) — can threat-model a system on request
- [ ] Control Framework Mapping (NIST CSF / CIS / ISO 27001 / CSA CCM) — know which governs which decision
- [ ] Cloud Well-Architected Frameworks (Security Pillar) — AWS and Azure both, since both are your active clouds
- [ ] Comfortable running the 4-step structure (requirements → architecture → deep-dive → trade-offs) live, unscripted, on a prompt you haven't seen before

### Ongoing Practice Cadence (not a 30-day item — a permanent habit)

- One system design practice prompt per week, indefinitely — treat it like a standing skill-maintenance habit, the same way you'd keep writing OPA rules to stay sharp
- Rotate through the practice prompts list above, then invent new ones as you encounter real scenarios at work
- Revisit a completed prompt a month later and see if your trade-off reasoning has improved — that's the actual signal of growth here, not completion

This is now a permanent fixture of your skillset tracking, not a checkbox to close out and move past.

# Protiviti UK Generic PM: topics and tools, by priority

Based on the JD (Transformation PM, banking / financial services, Agile + Jira/Confluence, governance) and your resume
(Technical PM at Coforge, US BFSI client, L2 production support, migration and onboarding, 25+ team).

**Weightage** = how likely and how important this is in the interview (all topics add up to 100%).
**Study order:** finish Priority 1 first (81%), then Priority 2 (14%), then Priority 3 (5%).

## ⚠️ Before you study: 2 checks
1. **Keep your story the same as your resume.** The resume says **25+ team** and **Coforge since Feb 2024** (about 2 years 10 months).
   If you say "15 people, 3 years", the panel will notice. Use: "a 25+ member team, around 3 years at Coforge"
   (or explain: "15 direct reports, 25+ in total").
2. **Your biggest gap vs the JD:** your resume reads as *production support / service delivery*, while the JD wants a
   *transformation* PM. Present your **migration and onboarding**, **monitoring integration (ServiceNow + Datadog + Control-M)** and
   **P1 automation** as **transformation programmes**: you changed process + technology + people, and measured benefits
   (80% lower MTTR, 70% less manual work, about 10 person-days saved a month). That is your strongest card.

---

## PRIORITY 1: must cover first (81%)

### 1. Transformation & change lifecycle (14%)
**What:** large changes to how a bank works (process, technology, people, operating model) delivered as a programme with
stages: business case → design → build/test → deploy → adopt → benefits tracking. Governance gates sit between the stages.
**Where:** core banking modernisation, cloud migration, digital onboarding, regulatory remediation.
**Example:** a UK bank moves account opening from branch paperwork to a mobile app; success = days to open an account fell
from 5 to same-day, not just "app went live".
**Your bridge:** the integration of monitoring and auto-ticketing = current state (manual L2) → future state (automated), benefits measured.

### 2. Delivery frameworks: Waterfall, Agile, Hybrid, SAFe, PRINCE2 (12%)
**What:** Waterfall = sequential, fixed scope; Agile/Scrum = 2-week sprints, evolving scope; Hybrid = Agile teams inside
Waterfall-style funding and stage gates (most common in banks); SAFe = Agile at scale with PI planning; PRINCE2 = UK's
standard structured PM method (stages, business case, project board).
**Where:** banks use Hybrid/SAFe for change; PRINCE2 language is common with UK clients.
**Example:** regulatory reporting change: fixed deadline and sign-offs (Waterfall gates), but the build is done in sprints in Jira (Agile).
**Your bridge:** migrations planned in phases with go/no-go gates + Agile work tracked in Azure DevOps/Jira.

### 3. Governance & reporting: SteerCo, stage gates, RAG, change control (10%)
**What:** who decides what (sponsor, steering committee, design authority, change board), reporting cadence (weekly status,
monthly SteerCo), RAG status, and formal change control for scope, time and cost changes.
**Where:** every bank programme; Protiviti is a risk and governance firm, so expect deep questions here.
**Example:** a milestone turns Amber; the PM brings 2 recovery options to SteerCo, the sponsor picks one, and it is recorded in the decision log.
**Your bridge:** release governance with go/no-go decisions, SLA reviews, executive reporting, Power BI KPI dashboards.

### 4. RAID: risks, assumptions, issues, dependencies (10%)
**What:** one log of risks (might happen), assumptions (unconfirmed beliefs), issues (happening now), dependencies (needed
from others), each with an owner, priority, action and date; reviewed weekly, top items escalated.
**Where:** core governance tool on every programme; the JD names "priorities, dependencies, risks, issues, milestones".
**Example:** the migration depends on the infrastructure team providing a new server by week 6; logged as a dependency and a risk, with a fallback date agreed.
**Your bridge:** you maintain risk registers and run war rooms; add how you track dependencies across App Support, DBA and Infra.

### 5. Stakeholder management: Business + Technology, RACI, communication (10%)
**What:** mapping stakeholders by power and interest, tailoring communication, RACI for ownership, translating tech issues into
business impact and business needs into tech requirements.
**Where:** every transformation; the JD stresses "Business and Technology alignment".
**Example:** Ops wants a feature before year-end and IT says the platform isn't ready; the PM shows the trade-off and SteerCo decides on an MVP.
**Your bridge:** "I turn technical issues into clear business updates for the client and leadership"; this is in your resume, so use it.

### 6. Banking & financial services domain (9%)
**What:** the segments: Retail (individuals: accounts, cards, mortgages), Commercial (SMEs/corporates: lending, cash management),
Institutional (large clients: custody, markets, treasury), Wealth/Private (high-net-worth: investments, advisory).
Key processes: payments, KYC/AML, lending, onboarding, trade finance.
**Where:** the JD lists all five segments; expect "which banking areas have you worked in?".
**Example:** KYC remediation: re-checking 200k customer files to meet AML rules, a typical Protiviti transformation.
**Your bridge:** US BFSI client (15+ critical apps) and your account work with Morgan Stanley, BNY Mellon, Société Générale
(institutional/investment banks). Know what your client's apps do for the business.

### 7. Jira (7%)
**What:** Agile work-tracking tool: epics → stories → tasks, sprint boards, backlog, dependency links, dashboards
(burndown, velocity), JQL filters for reports.
**Where:** standard in bank Agile teams; named in the JD.
**Example:** a PM builds a JQL filter "all blocked stories in Release 3" and shows it on a dashboard in the weekly status call.
**Your bridge:** your resume lists Jira + Azure DevOps Boards (same concepts); be ready to explain how you set up boards and reports.

### 8. UK financial regulation basics (5%)
**What:** regulators FCA (conduct) and PRA (prudential, Bank of England). Themes: Consumer Duty, Operational Resilience,
SM&CR (accountability), Basel 3.1 (capital), UK GDPR, AML rules.
**Where:** many UK bank transformations exist *because* of these; useful awareness for a "UK" role.
**Example:** an Operational Resilience programme maps a bank's important business services and tests that it can recover them within set tolerances.
**Your bridge:** incident management, SLAs and major outages = operational resilience in practice.

### 9. Confluence (4%)
**What:** team wiki/documentation tool linked to Jira: project charter, requirements, decision log, RAID, meeting notes,
runbooks, status pages.
**Where:** the "single source of truth" in Agile programmes; named in the JD.
**Example:** each sprint review's notes and decisions are on one Confluence page, linked to the Jira epics.
**Your bridge:** SOPs and runbooks you own → say you keep them in Confluence/SharePoint.

---

## PRIORITY 2: cover next (14%)

### 10. ITIL / ITSM & ServiceNow (3%)
**What:** ITIL = best-practice framework for IT services (incident, problem, change, release, SLA). ServiceNow = the leading
ITSM platform for tickets, changes, CMDB and workflows.
**Where:** run-the-bank operations; transformation must hand over into these processes at go-live.
**Example:** a new app goes live only after a ServiceNow change request is approved by the Change Advisory Board (CAB).
**Your bridge:** your core strength; use it to show you think about "operate after go-live" (hypercare, handover).

### 11. Migration & cutover planning (3%)
**What:** moving apps or data to a new platform or cloud: inventory, wave planning, testing, rehearsal (dress run), cutover
runbook, go/no-go, rollback plan, hypercare.
**Where:** core of most bank transformations (cloud, core banking, data platforms).
**Example:** a weekend cutover with an hour-by-hour runbook; at 2 am the go/no-go call decides to proceed, with rollback ready.
**Your bridge:** "application migration and onboarding" is in your resume; prepare one migration story in STAR format.

### 12. Planning & scheduling: MS Project / Smartsheet, Gantt, critical path, WBS (3%)
**What:** building a plan: WBS → tasks → dependencies → critical path → milestones → baseline; tools show it as a Gantt chart.
**Where:** programme-level planning even when teams run Agile.
**Example:** a Gantt chart shows UAT can't start until the data migration finishes; this is the critical path.
**Your bridge:** Monday.com is in your resume (similar Gantt/timeline features).

### 13. Budget, business case & benefits realisation (3%)
**What:** business case (cost vs benefit), budget tracking (planned vs actual vs forecast), SOWs, and benefits tracked after go-live;
EVM basics (CPI, SPI) if asked.
**Where:** sponsors and SteerCo judge programmes on this.
**Example:** the business case promised £500k/year savings; 6 months after go-live the PM reports £420k achieved.
**Your bridge:** you manage budgets and SOWs; 10 person-days a month saved is a benefits story.

### 14. People side of change: ADKAR, Kotter, training & adoption (2%)
**What:** ADKAR = Awareness, Desire, Knowledge, Ability, Reinforcement; Kotter = 8 steps for leading change. Covers comms,
training, change champions and adoption tracking.
**Where:** new systems fail if staff don't adopt them.
**Example:** before a new loan system launches, branch "super-users" are trained first and help colleagues.
**Your bridge:** getting the L2 team to trust auto-ticketing instead of manual checks.

---

## PRIORITY 3: good to know (5%)

### 15. Power BI & Excel reporting (2%)
**What:** dashboards for KPIs, RAG, SLA and budget; Excel for trackers and analysis.
**Example:** a Power BI dashboard shows SLA compliance by application for the monthly client review.
**Your bridge:** already on your resume; mention it in governance answers.

### 16. Azure DevOps & Azure Data Factory (1%)
**What:** Azure DevOps = boards, repos and CI/CD pipelines (similar to Jira + GitHub); ADF = cloud data pipelines (ETL).
**Example:** a failed nightly ADF pipeline delays a regulatory report; the PM coordinates the fix and informs stakeholders.

### 17. Identity & Access Management and controls: SailPoint (1%)
**What:** controls who has access to what (joiners, movers, leavers, access reviews); key for audit and regulators.
**Example:** a quarterly access review removes leavers' access before an audit.
**Your bridge:** strong link to Protiviti's risk and controls business; mention it.

### 18. Emerging banking themes: ISO 20022, Open Banking, cloud, AI/GenAI (1%)
**What:** ISO 20022 = richer payment messaging standard (CHAPS, SWIFT migrated); Open Banking = sharing data via APIs with consent;
AI = fraud detection, KYC automation, chatbots.
**Example:** a bank uses AI to auto-check KYC documents, cutting review time from days to hours.

---

## Certifications (awareness only)
PMP (global), **PRINCE2 (popular in the UK)**, SAFe / CSM (Agile), ITIL 4 (service management). If asked: "I'm planning
[PMP / PRINCE2]" only if true.

## If time is short before the interview (Thu 17 Dec, 12:30 pm)
Revise in this order: **#1 Transformation → #3 Governance → #4 RAID → #5 Stakeholders → #2 Frameworks → #6 Banking**,
and prepare **one STAR story** about your monitoring integration / P1 automation, told as a transformation.

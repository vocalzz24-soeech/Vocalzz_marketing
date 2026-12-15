# Protiviti UK Generic PM: every topic and tool, explained

For each item: **what it is / does** (one line), a **real example** (one line), and for tools, **sister tools**
(other tools that do the same job) plus **your match** from your resume.

**Your match key:**
- ✅ **You use it** (on your resume)
- 🔁 **You use a sister tool** (same job, different product; say "I've used X, which does the same as Y")
- ➕ **New for you** (awareness only; know what it does)

Priority: **P1** = cover first · **P2** = cover next · **P3** = good to know.

---

# PART A: TOPICS (concepts and skills)

## P1 topics: cover first (81% of interview weight)

### A1. Transformation & change lifecycle (14%)
- **What it is:** a large planned change to how a bank works (process, technology, people), run in stages from business case to benefits tracking.
- **Example:** a bank replaces paper-based account opening with a mobile app; success = account opened same day instead of 5 days.
- **Your link:** ServiceNow + Datadog + Control-M integration and P1 automation = manual → automated, with benefits measured.

### A2. Delivery frameworks: Waterfall, Agile (Scrum, Kanban), Hybrid, SAFe, PRINCE2 (12%)
- **What it is:** the method used to run delivery; Waterfall = plan everything up front, Agile = short sprints, Hybrid = Agile delivery inside stage-gated governance, SAFe = Agile across many teams, PRINCE2 = UK's standard structured method.
- **Example:** a regulatory deadline is fixed (Waterfall gates), but the development team builds it in 2-week sprints (Agile) = Hybrid.
- **Your link:** migrations run in phases with go/no-go gates; day-to-day work tracked in Azure DevOps / Jira.

### A3. Governance: steering committee, stage gates, RAG status, change control, decision log (10%)
- **What it is:** the structure for who decides what, how progress is reported, and how changes are approved.
- **Example:** the programme is Amber; the PM takes 2 recovery options to the monthly steering committee, the sponsor picks one, and it's recorded.
- **Your link:** release governance (go/no-go), SLA reviews, executive reporting.

### A4. RAID management: risks, assumptions, issues, dependencies (10%)
- **What it is:** one log tracking what might go wrong, what we assume, what has gone wrong, and what we need from others, each with an owner and date.
- **Example:** the migration depends on Infra delivering servers by week 6; logged as a dependency and a risk, with a fallback.
- **Your link:** risk registers, war rooms, dependencies across App Support, DBA and Infra.

### A5. Stakeholder management: Business + Technology alignment, RACI, communication plan (10%)
- **What it is:** identifying everyone affected, agreeing who owns what (RACI), and keeping business and tech aligned with regular, tailored updates.
- **Example:** Operations wants a feature by year-end, IT says the platform isn't ready; the PM shows the trade-off and leadership agrees an MVP.
- **Your link:** main client point of contact; "turn technical issues into clear business updates".

### A6. Banking & financial services domain (9%)
- **What it is:** knowing the segments (Retail, Commercial, Institutional, Wealth, Private) and processes (payments, lending, KYC/AML, onboarding, trade finance).
- **Example:** KYC remediation: re-checking 200,000 customer files to meet anti-money-laundering rules.
- **Your link:** US BFSI client with 15+ critical apps; Morgan Stanley, BNY Mellon, Société Générale accounts.

### A7. Agile working with Jira (7%) → see tool B1
### A8. UK financial regulation basics (5%)
- **What it is:** regulators FCA (conduct) and PRA (prudential); key rules: Consumer Duty, Operational Resilience, SM&CR, Basel 3.1, UK GDPR, AML.
- **Example:** an Operational Resilience programme proves a bank can restore payments within an agreed time after an outage.
- **Your link:** major incidents, SLAs, war rooms = operational resilience in practice.

### A9. Documentation with Confluence (4%) → see tool B2

## P2 topics: cover next (14%)

### A10. ITIL / IT service management: incident, problem, change, release, SLA (3%)
- **What it is:** best-practice framework for running IT services; transformation must hand over into these processes at go-live.
- **Example:** a new app goes live only after its change request is approved by the Change Advisory Board (CAB).
- **Your link:** your core strength.

### A11. Migration & cutover planning (3%)
- **What it is:** moving apps or data to a new platform: inventory, waves, rehearsal, cutover runbook, go/no-go, rollback, hypercare.
- **Example:** weekend cutover with an hour-by-hour runbook; 2 am go/no-go call, rollback plan ready.
- **Your link:** "application migration and onboarding" on your resume.

### A12. Planning & scheduling: WBS, Gantt chart, critical path, milestones, baseline (3%)
- **What it is:** breaking the work down, sequencing it with dependencies, and finding the chain of tasks that decides the end date.
- **Example:** UAT can't start until data migration finishes; that chain is the critical path.
- **Your link:** release and migration plans; Monday.com timelines.

### A13. Budget, business case & benefits realisation (3%)
- **What it is:** justifying cost vs benefit, tracking planned vs actual vs forecast spend, and proving benefits after go-live.
- **Example:** business case promised £500k/year savings; 6 months later the PM reports £420k achieved.
- **Your link:** budgets, SOWs; 10 person-days a month saved.

### A14. People side of change: ADKAR, Kotter, training, adoption (2%)
- **What it is:** making sure people actually adopt the change: awareness, training, change champions, reinforcement.
- **Example:** branch "super-users" are trained first on a new loan system and help their colleagues.
- **Your link:** getting the L2 team to trust auto-ticketing over manual checks.

## P3 topics: good to know (5%)

### A15. Reporting & KPIs/dashboards (2%)
- **What it is:** showing progress, SLA, budget and risk visually for leadership.
- **Example:** monthly dashboard showing SLA compliance by application.
- **Your link:** Power BI KPI dashboards.

### A16. Access controls & audit (1%)
- **What it is:** making sure only the right people have the right system access, proven for auditors.
- **Example:** quarterly access review removes leavers before an audit.
- **Your link:** SailPoint; strong link to Protiviti's risk and controls business.

### A17. Cloud & data concepts (1%)
- **What it is:** banks moving apps and data from their own data centres to Azure/AWS/GCP, and building data pipelines.
- **Example:** a bank moves its reporting database to Azure and rebuilds the nightly feeds in Azure Data Factory.
- **Your link:** Azure DevOps, Azure Data Factory.

### A18. Emerging banking themes: ISO 20022, Open Banking, AI/GenAI (1%)
- **What it is:** current big change themes in banking.
- **Example:** AI checks KYC documents automatically, cutting review time from days to hours.

---

# PART B: TOOLS (grouped by what they are used for)

## B1. Agile work tracking (P1: named in the JD)

**Jira** (Atlassian) ✅ · *on your resume; be ready to talk about how you use it*
- **What it does:** tracks Agile work as epics → stories → tasks on sprint boards, with backlogs, dashboards and reports.
- **Example:** the PM filters "all blocked stories in Release 3" and shows the dashboard in the weekly status call.
- **Sister tools:** Azure DevOps Boards, Rally (Broadcom), Monday.com, Trello, Asana, ServiceNow SPM.
- **Your match:** ✅ Jira on resume + ✅ Azure DevOps Boards + ✅ Monday.com, so the same concepts.

**Azure DevOps Boards** (Microsoft) ✅
- **What it does:** Microsoft's version of Jira: work items, sprints, boards, linked to code and pipelines.
- **Example:** each production fix is a work item linked to the code change and the release pipeline.
- **Sister tools:** Jira, Rally, GitLab Issues.

**Monday.com** ✅
- **What it does:** visual work management: task boards, timelines (Gantt), workload views, automations.
- **Example:** onboarding tracker for 15 applications showing each app's status and owner.
- **Sister tools:** Smartsheet, Asana, Trello, ClickUp, Wrike.

## B2. Documentation & knowledge (P1: Confluence named in the JD)

**Confluence** (Atlassian) ➕
- **What it does:** team wiki for project documents (charter, requirements, RAID, decision log, meeting notes, runbooks), linked to Jira.
- **Example:** every sprint review's decisions are on one Confluence page linked to the Jira epics.
- **Sister tools:** SharePoint, Notion, OneNote, ServiceNow Knowledge Base, Google Sites.
- **Your match:** 🔁 SOPs and runbooks you maintain (say where: SharePoint/ServiceNow KB); same purpose.

**SharePoint** (Microsoft) 🔁 *(if you use it at Coforge)*
- **What it does:** document storage and intranet sites with version control and permissions.
- **Example:** signed SOWs and the latest SOP versions kept in one SharePoint folder for the client.
- **Sister tools:** Confluence, Google Drive, Box.

## B3. Project planning & scheduling (P2)

**Microsoft Project** ➕
- **What it does:** detailed project plans with Gantt charts, dependencies, critical path, resources and baselines.
- **Example:** a 9-month migration plan showing the critical path from build → test → cutover.
- **Sister tools:** Smartsheet, Primavera P6, Monday.com timeline, Excel Gantt, Jira Advanced Roadmaps.
- **Your match:** 🔁 Monday.com timelines / Excel plans.

**Smartsheet** ➕
- **What it does:** spreadsheet-style project plans with Gantt, dependencies and dashboards; popular in banks and consulting.
- **Example:** programme milestone tracker shared with client and vendor teams.
- **Sister tools:** MS Project, Monday.com, Excel.
- **Your match:** 🔁 Monday.com.

## B4. Portfolio & programme management (PPM) (P3)

**Clarity PPM (Broadcom) / Planview / ServiceNow SPM / MS Project Online** ➕
- **What they do:** manage many projects together: demand intake, funding, resource capacity, portfolio dashboards.
- **Example:** the bank's change portfolio of 120 projects ranked by value and risk for annual funding.
- **Your match:** ➕ awareness only; 🔁 your resource and capacity planning is the same idea at team level.

## B5. IT service management (ITSM) (P2)

**ServiceNow** ✅
- **What it does:** tickets and workflows for incidents, problems, changes, requests, CMDB; also GRC, HR and project modules.
- **Example:** a Datadog alert auto-creates a P1 incident in ServiceNow and pages the on-call engineer (your automation).
- **Sister tools:** BMC Helix/Remedy, Jira Service Management, Cherwell, Freshservice, ManageEngine.

## B6. Monitoring & observability (P3)

**Datadog** ✅
- **What it does:** monitors apps, servers, logs and performance in real time and alerts when something breaks.
- **Example:** response time on the payments app spikes; Datadog alerts before customers notice.
- **Sister tools:** Splunk, Dynatrace, AppDynamics, New Relic, Grafana/Prometheus, Azure Monitor.

## B7. Batch job scheduling (P3)

**Control-M** (BMC) ✅
- **What it does:** schedules and runs automated batch jobs (end-of-day processing, file transfers, reports) and alerts on failures.
- **Example:** the nightly interest-calculation job fails at 1 am; Control-M flags it and a ticket is raised.
- **Sister tools:** Autosys (Broadcom), IBM Tivoli Workload Scheduler, Stonebranch, Azure Data Factory triggers.

## B8. Data integration / ETL (P3)

**Azure Data Factory (ADF)** ✅
- **What it does:** cloud pipelines that move and transform data between systems (ETL/ELT).
- **Example:** daily pipeline loads transactions from the core system into the reporting warehouse.
- **Sister tools:** Informatica, SSIS, Talend, Databricks, AWS Glue.

## B9. Version control & CI/CD (P3)

**GitHub** ✅
- **What it does:** stores code with version history and pull-request reviews; GitHub Actions automates build and deploy.
- **Example:** a fix is reviewed via pull request before being merged for release.
- **Sister tools:** Azure Repos/Pipelines, GitLab, Bitbucket, Jenkins.

## B10. Reporting & BI (P2/P3)

**Power BI** ✅
- **What it does:** builds interactive dashboards from data (SLA, KPI, budget, RAG).
- **Example:** monthly client review dashboard showing SLA met % per application.
- **Sister tools:** Tableau, Qlik, Looker, Excel dashboards.

**MS Excel** ✅
- **What it does:** trackers, RAID logs, budgets, analysis, pivot tables.
- **Example:** budget tracker of planned vs actual vs forecast by month.
- **Sister tools:** Google Sheets, Smartsheet.

## B11. Databases (P3)

**SQL Server** ✅
- **What it does:** Microsoft relational database storing application data; queried with SQL.
- **Example:** DBA team checks a failed job by querying the transaction table.
- **Sister tools:** Oracle, PostgreSQL, MySQL, DB2, Snowflake (cloud warehouse).

## B12. Identity & access management (P3, but a Protiviti strength)

**SailPoint** ✅
- **What it does:** manages user access: joiners, movers, leavers, role-based access, access certifications for audit.
- **Example:** quarterly access review where managers confirm or remove each team member's access.
- **Sister tools:** Saviynt, Okta, Microsoft Entra ID (Azure AD), CyberArk (privileged access), One Identity.

## B13. Governance, risk & compliance (GRC) (P3: very relevant to Protiviti)

**ServiceNow IRM/GRC · RSA Archer · MetricStream** ➕
- **What they do:** track risks, controls, audits, policies and regulatory compliance across the bank.
- **Example:** each Operational Resilience control is tested and evidenced in Archer for the regulator.
- **Your match:** 🔁 risk registers + SailPoint audit readiness.

## B14. Testing & quality (P3)

**Jira Xray / Zephyr · Micro Focus (OpenText) ALM · Selenium** ➕
- **What they do:** manage test cases, test runs and defects (ALM/Xray/Zephyr); Selenium automates UI tests.
- **Example:** UAT progress report: 420 test cases, 95% passed, 6 open defects before go/no-go.
- **Your match:** 🔁 release go/no-go decisions use the same test-exit information.

## B15. Collaboration & communication (P3)

**Microsoft Teams · Slack · Zoom · Outlook** ✅ (Teams/Outlook likely)
- **What they do:** meetings, chat, war-room bridges, status emails.
- **Example:** a major incident war room runs on a Teams bridge with a pinned status update every 30 minutes.

**Miro · Mural · Visio · Lucidchart** ➕
- **What they do:** whiteboards and process diagrams for workshops (current state / future state, process flows).
- **Example:** a future-state onboarding process mapped live with business users in Miro.
- **Your match:** 🔁 PowerPoint diagrams.

**MS PowerPoint** ✅
- **What it does:** steering committee packs and executive status decks.
- **Example:** one-page SteerCo summary: RAG, milestones, top 3 risks, decisions needed.

## B16. Cloud platforms (P3)

**Microsoft Azure** 🔁 (ADF, Azure DevOps) · **AWS** ➕ · **Google Cloud** ➕
- **What they do:** rent computing, storage, databases and services instead of owning data centres.
- **Example:** bank migrates 40 apps to Azure in 3 waves over 12 months.

## B17. Banking systems: awareness only (P3)

**Core banking: Temenos T24/Transact, Infosys Finacle, Oracle FLEXCUBE, Finastra** ➕
- **What they do:** the bank's main ledger: accounts, deposits, loans, interest.
- **Example:** core banking modernisation = moving from an old mainframe system to Temenos.

**KYC/AML: Fenergo (onboarding/KYC), NICE Actimize (AML monitoring)** ➕
- **What they do:** client onboarding checks and suspicious-transaction monitoring.
- **Example:** Fenergo rollout to digitise corporate client onboarding.

**Payments & markets: SWIFT, Murex / Calypso (trading & risk)** ➕
- **What they do:** SWIFT = cross-border payment messaging; Murex/Calypso = trading and treasury platforms (institutional banking).
- **Example:** ISO 20022 migration of SWIFT payment messages.

---

## How to use this in the interview
- If asked about a tool you don't use, name your **sister tool**: "I haven't used Confluence directly; we keep SOPs and runbooks in [SharePoint], which serves the same purpose, and I'm comfortable picking up Confluence quickly."
- Lead with your ✅ tools when they fit: ServiceNow, Datadog, Control-M, Azure DevOps, Power BI, SailPoint.

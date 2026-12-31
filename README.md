# Alfredo Augusto Petri

**Full Stack Software Engineer | Generative AI & AI Agents | Software Architecture**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/alfredo-petri/alfredo-petri/main/assets/ascent-night.webp">
  <img src="https://raw.githubusercontent.com/alfredo-petri/alfredo-petri/main/assets/ascent-day.webp" width="100%" alt="A mountaineer follows a snowy ridge toward the summit.">
</picture>

I build software that uses **generative AI** to automate business processes, and **developer tools** that change how engineering teams plan, implement, and review software.

My work combines software architecture, AI agent orchestration, and context engineering. I design systems that define what agents can access, how their work is validated, and which decisions require human approval.

## 🏔️ Selected projects

### [Scriptum](https://github.com/alfredo-petri/scriptum) — AI agents and editorial governance

[![Latest Scriptum release](assets/activity/scriptum.svg)](https://github.com/alfredo-petri/scriptum/releases/latest) [![Library CI](https://github.com/alfredo-petri/scriptum/actions/workflows/ci.yml/badge.svg)](https://github.com/alfredo-petri/scriptum/actions/workflows/ci.yml)

A headless multilingual publishing engine where AI agents can propose content changes, but publication remains a human decision.

I designed the agent execution model around scoped permissions, execution budgets, approval workflows, and transactional authorization. Published content remains tied to an approved revision, even while new changes are being proposed.

[Agent architecture](https://github.com/alfredo-petri/scriptum/blob/main/docs/agents.md) · [Run executor](https://github.com/alfredo-petri/scriptum/blob/main/docs/executor.md) · [Authorization tests](https://github.com/alfredo-petri/scriptum/blob/main/test/g03-run-revocation.test.ts)

### [AI Dev Framework](https://github.com/alfredo-petri/ai-dev-framework) — AI-assisted software engineering

[![Latest AI Dev Framework release](assets/activity/ai-dev-framework.svg)](https://github.com/alfredo-petri/ai-dev-framework/releases/latest) [![Publish to npm](https://github.com/alfredo-petri/ai-dev-framework/actions/workflows/npm-publish.yml/badge.svg)](https://github.com/alfredo-petri/ai-dev-framework/actions/workflows/npm-publish.yml)

A portable framework for coordinating specialized AI agents, reusable skills, and engineering workflows across development tools.

I built a CLI and a shared set of instructions that organize development around approved specifications, explicit contracts, implementation, testing, and independent code review.

[Agent orchestration](https://github.com/alfredo-petri/ai-dev-framework/blob/master/agents/feature-module-agent.md) · [Quality review](https://github.com/alfredo-petri/ai-dev-framework/blob/master/sub-agents/quality-guardian.md) · [CLI implementation](https://github.com/alfredo-petri/ai-dev-framework/blob/master/bin/cli.js)

### [Morpheus](https://github.com/alfredo-petri/morpheus) — Programmable design systems

[![Latest Morpheus release](assets/activity/morpheus.svg)](https://github.com/alfredo-petri/morpheus/releases/latest) [![Package contract](https://github.com/alfredo-petri/morpheus/actions/workflows/package.yml/badge.svg)](https://github.com/alfredo-petri/morpheus/actions/workflows/package.yml)

A framework-independent design system that allows visual patterns to change while preserving brand identity, content, and accessibility constraints.

I separated the design core from its rendering adapters and exposed the same commands and domain rules to both a visual editor and AI agents through the Model Context Protocol (MCP).

[Design core](https://github.com/alfredo-petri/morpheus/blob/main/docs/core.md) · [MCP tools](https://github.com/alfredo-petri/morpheus/blob/main/docs/design-mcp.md) · [Code examples](https://github.com/alfredo-petri/morpheus/tree/main/examples)

<!-- activity:start -->
### GitHub activity across these projects

<img src="assets/activity/projects.svg" width="540" alt="Across the three selected projects: 305 commits by me on default branches, 29 merged pull requests and 22 published releases.">

<details>
<summary>View breakdown by repository</summary>

- **[Scriptum](https://github.com/alfredo-petri/scriptum)** — [141 commits](https://github.com/alfredo-petri/scriptum/commits/?author=alfredo-petri) · [15 merged PRs](https://github.com/alfredo-petri/scriptum/pulls?q=is%3Apr+is%3Amerged) · [11 releases](https://github.com/alfredo-petri/scriptum/releases)
- **[AI Dev Framework](https://github.com/alfredo-petri/ai-dev-framework)** — [14 commits](https://github.com/alfredo-petri/ai-dev-framework/commits/?author=alfredo-petri) · [0 merged PRs](https://github.com/alfredo-petri/ai-dev-framework/pulls?q=is%3Apr+is%3Amerged) · [1 release](https://github.com/alfredo-petri/ai-dev-framework/releases)
- **[Morpheus](https://github.com/alfredo-petri/morpheus)** — [150 commits](https://github.com/alfredo-petri/morpheus/commits/?author=alfredo-petri) · [14 merged PRs](https://github.com/alfredo-petri/morpheus/pulls?q=is%3Apr+is%3Amerged) · [10 releases](https://github.com/alfredo-petri/morpheus/releases)

Commit counts cover my work on each default branch. Merged pull requests and published releases are project totals.

</details>
<!-- activity:end -->

## 🧭 Engineering approach

- **Architecture:** I use Domain-Driven Design, Clean Architecture, and explicit contracts to keep business logic independent of frameworks, databases, and external providers.
- **AI governance:** I define tool permissions, execution boundaries, validation criteria, and human approval requirements for AI agents.
- **Development:** I use spec-driven development to coordinate planning, implementation, testing, and code review across human and AI contributors.
- **Reliability:** I design for concurrency, idempotency, failure recovery, and traceability, and verify these behaviors through automated tests and continuous integration.

## 🏢 Enterprise engineering

At **Sipal**, I develop AI-powered automation solutions and make architectural decisions across backend services and web applications. I integrate proprietary systems, third-party solutions, and enterprise platforms such as SAP ERP.

For invoice processing, I combined **multimodal OCR** with **large language models** to extract and validate document data. Our automation captured previously unrecorded operational data, helped teams identify bottlenecks, and reduced operating costs, manual errors, and processing time.

Previously, at **Bike Fácil**, I led frontend architecture and development for white-label web and mobile applications, integrating IoT devices and real-time communication into an urban mobility platform.

## 🛠️ Technologies

- **AI & automation:** LLMs, AI agents, MCP, context engineering, prompt engineering, multimodal OCR
- **Application development:** TypeScript, Node.js, NestJS, React, Next.js, React Native
- **Data & infrastructure:** PostgreSQL, MongoDB, SQL Server, Docker, GitHub Actions
- **Testing:** Vitest, Jest, Playwright, Testing Library

## 🤝 Connect

[![LinkedIn](assets/linkedin.svg)](https://www.linkedin.com/in/alfredo-augusto-petri/) [![Portfolio](assets/portfolio.svg)](https://alfredopetri.dev.br)

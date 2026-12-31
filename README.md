# Alfredo Augusto Petri

**Full Stack Software Engineer | Generative AI & AI Agents | Software Architecture**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/alfredo-petri/alfredo-petri/main/assets/ascent-night.webp">
  <img src="https://raw.githubusercontent.com/alfredo-petri/alfredo-petri/main/assets/ascent-day.webp" width="100%" alt="A mountaineer follows a snowy ridge toward the summit.">
</picture>

I build software that uses **generative AI** to automate business processes, and **developer tools** that change how engineering teams plan, implement, and review software.

My work combines software architecture, AI agent orchestration, and context engineering. I design systems that define what agents can access, how their work is validated, and which decisions require human approval.

## Selected projects

### [<img src="assets/activity/scriptum-header.svg" width="100%" height="96" alt="Scriptum — AI agents and editorial governance">](https://github.com/alfredo-petri/scriptum)

A headless multilingual publishing engine where AI agents can propose content changes, but publication remains a human decision.

I designed the agent execution model around scoped permissions, execution budgets, approval workflows, and transactional authorization. Published content remains tied to an approved revision, even while new changes are being proposed.

[![Agent architecture](assets/skills/agent-architecture.svg)](https://github.com/alfredo-petri/scriptum/blob/main/docs/agents.md) [![Run executor](assets/skills/run-executor.svg)](https://github.com/alfredo-petri/scriptum/blob/main/docs/executor.md) [![Authorization tests](assets/skills/authorization-tests.svg)](https://github.com/alfredo-petri/scriptum/blob/main/test/g03-run-revocation.test.ts)\
<sub>[Latest release](https://github.com/alfredo-petri/scriptum/releases/latest) · [Library CI](https://github.com/alfredo-petri/scriptum/actions/workflows/ci.yml)</sub>

### [<img src="assets/activity/ai-dev-framework-header.svg" width="100%" height="96" alt="AI Dev Framework — AI-assisted software engineering">](https://github.com/alfredo-petri/ai-dev-framework)

A portable framework for coordinating specialized AI agents, reusable skills, and engineering workflows across development tools.

I built a CLI and a shared set of instructions that organize development around approved specifications, explicit contracts, implementation, testing, and independent code review.

[![Agent orchestration](assets/skills/agent-orchestration.svg)](https://github.com/alfredo-petri/ai-dev-framework/blob/master/agents/feature-module-agent.md) [![Quality review](assets/skills/quality-review.svg)](https://github.com/alfredo-petri/ai-dev-framework/blob/master/sub-agents/quality-guardian.md) [![CLI implementation](assets/skills/cli-implementation.svg)](https://github.com/alfredo-petri/ai-dev-framework/blob/master/bin/cli.js)\
<sub>[Latest release](https://github.com/alfredo-petri/ai-dev-framework/releases/latest) · [Publish to npm](https://github.com/alfredo-petri/ai-dev-framework/actions/workflows/npm-publish.yml)</sub>

### [<img src="assets/activity/morpheus-header.svg" width="100%" height="96" alt="Morpheus — Programmable design systems">](https://github.com/alfredo-petri/morpheus)

A framework-independent design system that allows visual patterns to change while preserving brand identity, content, and accessibility constraints.

I separated the design core from its rendering adapters and exposed the same commands and domain rules to both a visual editor and AI agents through the Model Context Protocol (MCP).

[![Design core](assets/skills/design-core.svg)](https://github.com/alfredo-petri/morpheus/blob/main/docs/core.md) [![MCP tools](assets/skills/mcp-tools.svg)](https://github.com/alfredo-petri/morpheus/blob/main/docs/design-mcp.md) [![Code examples](assets/skills/code-examples.svg)](https://github.com/alfredo-petri/morpheus/tree/main/examples)\
<sub>[Latest release](https://github.com/alfredo-petri/morpheus/releases/latest) · [Package contract](https://github.com/alfredo-petri/morpheus/actions/workflows/package.yml)</sub>

## Engineering approach

- **Architecture:** I use Domain-Driven Design, Clean Architecture, and explicit contracts to keep business logic independent of frameworks, databases, and external providers.
- **AI governance:** I define tool permissions, execution boundaries, validation criteria, and human approval requirements for AI agents.
- **Development:** I use spec-driven development to coordinate planning, implementation, testing, and code review across human and AI contributors.
- **Reliability:** I design for concurrency, idempotency, failure recovery, and traceability, and verify these behaviors through automated tests and continuous integration.

## Enterprise engineering

At **Sipal**, I develop AI-powered automation solutions and make architectural decisions across backend services and web applications. I integrate proprietary systems, third-party solutions, and enterprise platforms such as SAP ERP.

For invoice processing, I combined **multimodal OCR** with **large language models** to extract and validate document data. Our automation captured previously unrecorded operational data, helped teams identify bottlenecks, and reduced operating costs, manual errors, and processing time.

Previously, at **Bike Fácil**, I led frontend architecture and development for white-label web and mobile applications, integrating IoT devices and real-time communication into an urban mobility platform.

## Technologies

- **AI & automation:** LLMs, AI agents, MCP, context engineering, prompt engineering, multimodal OCR
- **Application development:** TypeScript, Node.js, NestJS, React, Next.js, React Native
- **Data & infrastructure:** PostgreSQL, MongoDB, SQL Server, Docker, GitHub Actions
- **Testing:** Vitest, Jest, Playwright, Testing Library

## Connect

<p align="center">
  <a href="https://www.linkedin.com/in/alfredo-augusto-petri/"><img src="assets/connect/linkedin-sunrise.svg" width="49%" height="88" alt="LinkedIn — Alfredo Augusto Petri"></a>
  <a href="https://alfredopetri.dev.br"><img src="assets/connect/portfolio-moonlight.svg" width="49%" height="88" alt="Portfolio — alfredopetri.dev.br"></a>
</p>

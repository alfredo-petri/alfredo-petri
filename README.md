# Alfredo Augusto Petri

**Full Stack Software Engineer | Generative AI & AI Agents | Software Architecture**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/alfredo-petri/alfredo-petri/main/assets/ascent-night.webp">
  <img src="https://raw.githubusercontent.com/alfredo-petri/alfredo-petri/main/assets/ascent-day.webp" width="100%" alt="A mountaineer follows a snowy ridge toward the summit.">
</picture>

I build **generative AI systems** for business automation and **developer tools** for planning, implementation, and code review.

When I design AI agents, I define what context they receive, which tools they can use, and when they need human approval.

## Selected projects

### [<img src="assets/activity/scriptum-header.svg" width="100%" height="76" alt="Scriptum — AI agents and editorial governance">](https://github.com/alfredo-petri/scriptum)

In Scriptum, AI agents can propose translations but cannot publish them. Readers see the last approved revision until an editor publishes a new one.

I designed the [worker](https://github.com/alfredo-petri/scriptum/blob/main/src/core/agents/worker.ts) to recheck permissions inside the transaction. If access is revoked mid-run, Scriptum rejects the write but records the cost of the model call.

[![Agent architecture](assets/skills/agent-architecture.svg)](https://github.com/alfredo-petri/scriptum/blob/main/docs/agents.md) [![Run executor](assets/skills/run-executor.svg)](https://github.com/alfredo-petri/scriptum/blob/main/src/ai/executor.ts) [![Authorization tests](assets/skills/authorization-tests.svg)](https://github.com/alfredo-petri/scriptum/blob/main/test/g03-run-revocation.test.ts)\
<sub>[Latest release](https://github.com/alfredo-petri/scriptum/releases/latest) · [Library CI](https://github.com/alfredo-petri/scriptum/actions/workflows/ci.yml)</sub>

### [<img src="assets/activity/ai-dev-framework-header.svg" width="100%" height="76" alt="AI Dev Framework — AI-assisted software engineering">](https://github.com/alfredo-petri/ai-dev-framework)

I built an open-source framework for software development with AI agents. A CLI and a Model Context Protocol (MCP) server, read-only by default, give different coding tools the same instructions and reusable skills.

In the optional supervised mode, each task needs a signed human approval and must pass verification before the final review. Agents can request approval but cannot sign it, and the framework never merges their changes.

[![MCP server](assets/skills/mcp-server.svg)](https://github.com/alfredo-petri/ai-dev-framework/blob/master/bin/mcp.js) [![Supervised runtime](assets/skills/supervised-runtime.svg)](https://github.com/alfredo-petri/ai-dev-framework/blob/master/docs/runtime.md) [![Approval tests](assets/skills/approval-tests.svg)](https://github.com/alfredo-petri/ai-dev-framework/blob/master/test/runtime.test.js)\
<sub>[Changelog](https://github.com/alfredo-petri/ai-dev-framework/blob/master/CHANGELOG.md) · [Publish to npm](https://github.com/alfredo-petri/ai-dev-framework/actions/workflows/npm-publish.yml)</sub>

### [<img src="assets/activity/morpheus-header.svg" width="100%" height="76" alt="Morpheus — Programmable design systems">](https://github.com/alfredo-petri/morpheus)

Morpheus lets designers switch visual patterns without losing brand settings. I separated design rules and contrast checks from the rendering adapters.

I generate Model Context Protocol (MCP) tools from the visual editor’s command catalog so AI agents follow the same rules as human editors.

[![Design core](assets/skills/design-core.svg)](https://github.com/alfredo-petri/morpheus/blob/main/docs/core.md) [![MCP tools](assets/skills/mcp-tools.svg)](https://github.com/alfredo-petri/morpheus/blob/main/src/mcp/tools.ts) [![MCP tests](assets/skills/mcp-tests.svg)](https://github.com/alfredo-petri/morpheus/blob/main/test/editor-mcp.test.ts)\
<sub>[Latest release](https://github.com/alfredo-petri/morpheus/releases/latest) · [Package CI](https://github.com/alfredo-petri/morpheus/actions/workflows/package.yml)</sub>

## How I design software

- **AI governance.** I define which tools an agent can use, set execution budgets, and test what happens when permissions change.
- **Architecture.** I use domain-driven design and [explicit contracts](https://github.com/alfredo-petri/morpheus/blob/main/src/editor/commands.ts) to keep business rules independent of frameworks and providers.
- **Backend reliability.** My portfolio’s [Fastify API](https://github.com/alfredo-petri/portfolio/blob/main/apps/api/src/contact/routes.ts) handles retries without duplicating messages. Integration tests cover [idempotency conflicts](https://github.com/alfredo-petri/portfolio/blob/main/apps/api/src/contact/idempotent-contact-message.int.test.ts) and [jobs that expire in the queue](https://github.com/alfredo-petri/portfolio/blob/main/apps/worker/src/concurrency.int.test.ts).

## Industry experience

At **Sipal**, I design backend services and web dashboards for business automation. I integrate internal applications and third-party services with platforms such as SAP ERP.

I combined **multimodal OCR and large language models** to extract and validate invoice data. Our automation captured previously unrecorded data, helping teams trace transactions and identify bottlenecks. It also reduced processing time, costs, and manual errors. I added audit trails so teams can see who changed permissions and when.

At **Bike Fácil**, I led frontend architecture and development for white-label web and mobile apps that connect to smart bike stations and use WebSockets for real-time notifications.

## Technologies

- **AI:** Context engineering, prompt engineering, agent skills, MCP, multimodal OCR
- **Applications:** TypeScript, Node.js, NestJS, Fastify, React, Next.js, React Native
- **Data and delivery:** PostgreSQL, MongoDB, SQL Server, Docker, GitHub Actions
- **Testing:** Vitest, Jest, Playwright, Testing Library

## Connect

<p align="center">
  <a href="https://www.linkedin.com/in/alfredo-augusto-petri/"><img src="assets/connect/linkedin-sunrise.svg" width="49%" height="88" alt="LinkedIn — Alfredo Augusto Petri"></a>
  <a href="https://alfredopetri.dev.br"><img src="assets/connect/portfolio-moonlight.svg" width="49%" height="88" alt="Portfolio — alfredopetri.dev.br"></a>
</p>

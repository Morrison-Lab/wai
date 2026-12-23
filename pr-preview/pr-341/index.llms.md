# Working with AI

Code

Published

Last modified: 2026-12-23 06:32:43 (PST)

This site collects the Morrison Lab’s notes on working responsibly and effectively with AI coding assistants: what they are, how to use them, and the policies lab members follow when using them.

It is written first for members of the lab, and then for anyone who is setting up AI agents to work on research code. The policies bind Morrison Lab members only; other readers are welcome to adapt them.

> **WARNING:**
>
> As of early 2026, AI coding assistant technology is changing extremely rapidly, and we are just beginning to figure out how to use these tools effectively ourselves. All information on this site should be taken with extra caution, as best practices and capabilities continue to evolve.

## 1 Chapters

### 1.1 Policy

The rules lab members follow.

- [**Policies for Using AI**](chapters/ai-use-policies.llms.md): responsibility for validation, disclosure, attribution, and using AI for journal articles

### 1.2 Concepts

What coding agents are and how they are built.

- [**Coding Agents**](chapters/coding-agents.llms.md): what language models and coding agents are; platforms and catalogs; when and how to work with them; prompt formats; and benefits, hazards, and best practices
- [**Agent and Harness Architecture**](chapters/agent-architecture.llms.md): how harnesses, agent execution loops, and runtime environments are engineered, and the 2026 harness landscape

### 1.3 Practice

How to set agents up and work with them.

- [**Configuring and Extending Agents**](chapters/agent-customization.llms.md): configuring agent environments, instructions, Agent Skills (`SKILL.md`), MCP servers, plugins, and developer extensions
- [**Pull-Request Workflow with Agents**](chapters/pr-workflow-with-agents.llms.md): filing issues, claiming work, driving a pull request to a clean, mergeable state, and agent-assisted automated code review
- [**Orchestrating Teams of Agents**](chapters/agent-orchestration.llms.md): when running several agents at once is worth the cost, what we already use for it, outside orchestrators (Agent Teams, Inflexa, TORQCLAW, Oh My OpenCode), and multi-agent frameworks
- [**AI for Math and Statistics**](chapters/ai-for-math.llms.md): reasoning models for mathematics and statistics, formal proof assistants, and benchmarks
- [**Applied Statistics in the Era of Coding Agents**](chapters/applied-stats-with-agents.llms.md): what an applied statistician still needs to know when an agent writes the code, and how to check its claims against primary sources
- [**Data Dictionaries for Humans and Agents**](chapters/data-dict.llms.md): `data-dict.yaml` for making dataset context accessible to both humans and AI agents (see [data-dict.tidyverse.org](https://data-dict.tidyverse.org/))

### 1.4 Running Models Yourself

How to run agents offline, or on a model endpoint you choose.

- [**Local Models and Offline Agents**](chapters/local-models.llms.md): running agents offline, connecting open harnesses to local Ollama and OpenRouter endpoints, and evaluating small local models

### 1.5 Tool Notes

Notes on particular products, which date fastest.

- [**Grok Bot and Alternatives**](chapters/grok-bot-and-alternatives.llms.md): persistent teammates with their own computer (Grok Bot, Rakazo, OpenClaw), collaborative workspaces (Claude Cowork, Gemini Spark), and hosted agent offices
- [**Benchbook: A Personal Wiki Under Contract**](chapters/benchbook.llms.md): a plain-markdown, git-versioned wiki that an AI agent maintains under a written contract (see [benchbook](https://github.com/Ulef1005/benchbook))
- [**Make: Visual Automation and AI Agents**](chapters/make.llms.md): visual, no-code canvas for 3,000+ apps, scenarios, and AI agents with Make Grid and MCP (see [make.com](https://www.make.com/en))

## 2 Formats

The notes are available in multiple formats:

- **HTML Website**: Navigate using the sidebar or the navbar menus, which group the chapters into the same five parts
- **RevealJS Slides**: Each chapter can generate a presentation format with `-slides.html` suffix
- **PDF Handouts**: Each chapter can generate a PDF handout with `-handout.pdf` suffix
- **DOCX Documents**: Each chapter can generate a Microsoft Word document with `.docx` extension

## 3 Where things live

The lab keeps its guidance in several places, which differ in subject and in reader:

- **Working with AI** (this site) explains to people how to work with AI agents, and states the lab’s policies on using them.

- [**`ai-config`**](https://github.com/Morrison-Lab/ai-config) holds the rules and skills that the agents themselves load. It stays separate from this site because agents read its main rule file at the start of every session, so that file must stay short, while an explanation needs room.

- [***Principles of Scientific Computing***](https://morrison-lab.github.io/psc/) (psc) covers writing, organizing, sharing, and maintaining research code, whether or not an agent is involved.

- [***Principles of Scientific Writing***](https://morrison-lab.github.io/psw/) (psw) covers writing about research and statistical analysis.

- [***Principles of Data Visualization***](https://morrison-lab.github.io/pdv/) (pdv) covers figures.

When people and agents need the same text, it is written once and copied by a script. Most of it is written in `ai-config` and copied here, such as parts of [Pull-Request Workflow with Agents](chapters/pr-workflow-with-agents.llms.md); two short pieces are written here and copied into `ai-config`.

## 4 About this website

This website is built with [Quarto](https://quarto.org/), an open-source scientific and technical publishing system, from the [`qwt` (Quarto Website Template)](https://github.com/Morrison-Lab/qwt).

That template’s structure comes from the [UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/), which is in turn adapted from the [Benjamin-Chung Lab Manual](https://jadebc.github.io/lab-manual/index.html). This site’s own content also began as the “Working with AI” chapter of the UCD-SERG Lab Manual. That chapter had grown large enough to deserve a dedicated site.

## 5 Building the website

To render the website locally:

``` bash
quarto render
```

To preview the website with live reload:

``` bash
quarto preview
```

The rendered output will be in the `_site/` directory, which is published to GitHub Pages.

## 6 License

See [`LICENSE`](https://github.com/Morrison-Lab/wai/blob/main/LICENSE).

## References

Back to top

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="CyberSec-Skills — Reusable AI Agent Skills for defensive security operations" src="./assets/hero-dark.svg" width="840" height="336" />
</picture><br>
<a href="#available-skills" title="Browse available defensive AI agent skills"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-catalog-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-catalog-light.svg" /><img alt="Skills Catalog" src="./assets/nav-catalog-dark.svg" width="174" height="30" /></picture></a> <a href="#quick-start" title="Clone and configure skills in Claude Code"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-quickstart-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-quickstart-light.svg" /><img alt="Quick Start" src="./assets/nav-quickstart-dark.svg" width="174" height="30" /></picture></a> <a href="https://nlx64.github.io/blog/agent-skills-defensive-automation/" title="Agent Skills for Defensive Automation"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-blog-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-blog-light.svg" /><img alt="Read Blog Post" src="./assets/nav-blog-dark.svg" width="174" height="30" /></picture></a> <a href="https://agentskills.io" title="Agent Skills open standard specification"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-standard-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-standard-light.svg" /><img alt="AgentSkills.io Standard" src="./assets/nav-standard-dark.svg" width="174" height="30" /></picture></a><br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/architecture-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/architecture-light.svg" />
  <img alt="CyberSec-Skills three-panel architecture: PDF-TRIAGE-PLUS, Agent Harnesses, and Guardrails" src="./assets/architecture-dark.svg" width="840" height="278" />
</picture>
</div>

---

## About

**CyberSec-Skills** is an open-source collection of reusable AI Agent Skills engineered to help security analysts automate repetitive triage and focus on investigating real threats and defending systems.

The goal is straightforward: **ship practical, open-standard workflows that actually help defenders** — no fluff, just repeatable operational tooling with explicit security guardrails.

All skills follow the [Agent Skills open standard](https://agentskills.io), making them portable across **Claude Code**, **Codex**, **GitHub Copilot**, and other compatible AI coding agents. Use them, fork them, and adapt them to your defensive workflows.

> **Architecture & Rationale:** Read the full write-up — [Agent Skills for Defensive Automation](https://nlx64.github.io/blog/agent-skills-defensive-automation/)

---

## Available Skills

| Skill | Category | Description | Status |
|-------|----------|-------------|--------|
| [`pdf-triage-plus`](skills/document-analysis/pdf-triage-plus/SKILL.md) | Document Analysis | Static structural triage for suspicious PDFs — catches evasion techniques AV misses | `IN-DEV` |

Browse the full catalog index in [skills/README.md](skills/README.md) or start a new skill from [templates/SKILL_TEMPLATE.md](templates/SKILL_TEMPLATE.md). Additional defensive skills are actively being developed and added regularly.

---

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/NLx64/CyberSec-Skills.git
cd CyberSec-Skills
```

### Usage with Claude Code / Codex

Copy or symlink any skill directory into your project (`.claude/skills/`) or personal (`~/.claude/skills/`) skills directory:

```bash
mkdir -p ~/.claude/skills
cp -r ./skills/document-analysis/pdf-triage-plus ~/.claude/skills/pdf-triage-plus
```

---

## Skill Format

Each skill follows the [Agent Skills standard](https://agentskills.io) using YAML frontmatter paired with structured Markdown instructions:

```yaml
---
name: skill-name
description: Brief description of what the skill does
version: 1.0.0
author: NLx64
tags: [security, detection, blue-team]
---

# Skill Instructions

Detailed instructions for the AI agent...
```

---

## Security Considerations

When deploying AI agents in defensive security operations, enforce these core controls:

- **Prompt Injection**: Analyzed artifacts (documents, scripts, logs, and payloads) are untrusted input and may contain adversarial instructions designed to hijack agent behavior.
- **Hallucination**: Always verify agent triage conclusions, risk scores, and extracted IOCs with human review before escalating or blocking.
- **Approval Gates**: Enforce human-in-the-loop (HITL) approval gates before executing any critical, external, or state-changing actions.

---

## Contributing

Have a defensive skill that could help other analysts? Pull requests are welcome.

1. Fork the repository
2. Create your skill following the standard format ([SKILL_TEMPLATE.md](templates/SKILL_TEMPLATE.md))
3. Submit a Pull Request

See [CONTRIBUTING.md](docs/CONTRIBUTING.md) for detailed contribution guidelines and conventions.

---

## Resources

- [Agent Skills Standard](https://agentskills.io) — Official specification for portable AI agent skills
- [Agent Skills for Defensive Automation](https://nlx64.github.io/blog/agent-skills-defensive-automation/) — Design motivation, architecture, and guardrail patterns
- [Skills Directory](skills/README.md) — Directory layout and catalog overview
- [Skill Template](templates/SKILL_TEMPLATE.md) — Starter scaffold for authoring new defensive skills

---

## License

Released under the [MIT License](LICENSE) — free to use, modify, and share.

---

<div align="center">

**Nathan Ferreira** — [@NLx64](https://github.com/NLx64) · *Building tools for defenders, by a defender*

<a href="https://github.com/NLx64" title="Nathan Ferreira (@NLx64) on GitHub"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-profile-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-profile-light.svg" /><img alt="NLx64 GitHub Profile" src="./assets/nav-profile-dark.svg" width="174" height="30" /></picture></a> <a href="https://nlx64.github.io" title="NLx64 Research Lab"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-lab-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-lab-light.svg" /><img alt="NLx64 Research Lab" src="./assets/nav-lab-dark.svg" width="174" height="30" /></picture></a> <a href="https://github.com/NLx64/CrowdStrike-Knowledge-Base" title="Production Falcon LogScale CQL detections"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-cskb-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-cskb-light.svg" /><img alt="CrowdStrike Knowledge Base" src="./assets/nav-cskb-dark.svg" width="174" height="30" /></picture></a> <a href="https://www.linkedin.com/in/nathan-ferreira-067035193/" title="Nathan Ferreira on LinkedIn"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-linkedin-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-linkedin-light.svg" /><img alt="Connect on LinkedIn" src="./assets/nav-linkedin-dark.svg" width="174" height="30" /></picture></a><br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img alt="NLx64 Research Lab — Defensive AI Agent Skills — MIT" src="./assets/footer-dark.svg" width="840" height="56" />
</picture>
</div>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="CyberSec-Skills — Exploded isometric X-ray dissection of an AV-bypassing PDF (VT 0/63 to 95/100 structural risk score)" src="./assets/hero-dark.svg" width="840" height="384" />
</picture><br>
<a href="#available-skills" title="Browse available defensive AI agent skills"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-catalog-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-catalog-light.svg" /><img alt="Skills Catalog" src="./assets/nav-catalog-dark.svg" width="174" height="30" /></picture></a> <a href="#quick-start" title="Clone and configure skills in Claude Code"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-quickstart-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-quickstart-light.svg" /><img alt="Quick Start" src="./assets/nav-quickstart-dark.svg" width="174" height="30" /></picture></a> <a href="https://nlx64.github.io/blog/agent-skills-defensive-automation/" title="Agent Skills for Defensive Automation"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-blog-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-blog-light.svg" /><img alt="Read Blog Post" src="./assets/nav-blog-dark.svg" width="174" height="30" /></picture></a> <a href="https://agentskills.io" title="Agent Skills open standard specification"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-standard-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-standard-light.svg" /><img alt="AgentSkills.io Standard" src="./assets/nav-standard-dark.svg" width="174" height="30" /></picture></a>
</div>

<div align="center">
<a id="about"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sec-about-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/sec-about-light.svg" />
  <img alt="SEC-01 // About and Methodology — 0/63 VT to 95/100 Structural" src="./assets/sec-about-dark.svg" width="840" height="34" />
</picture>
</div>

Signature-based antivirus routinely misses modern document-borne threats: layered `/ObjStm` streams, obfuscated JavaScript payloads, and sandbox-evasion hooks can land **0/63 on VirusTotal** while still carrying critical malicious behavior.

**CyberSec-Skills** turns repeatable blue-team triage methodologies — starting with [`pdf-triage-plus`](skills/document-analysis/pdf-triage-plus/SKILL.md), which caught **0/63 AV-bypassing PDFs at 95/100 structural risk** — into portable, open-standard AI Agent Skills. Every skill packages deterministic analysis steps and explicit guardrails in a standard `SKILL.md` file following [agentskills.io](https://agentskills.io), so security analysts can run the exact same defensive playbook across **Claude Code**, **Codex**, and **GitHub Copilot** while focusing human judgment on real investigations.

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/about-skill-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/about-skill-light.svg" />
  <img alt="How pdf-triage-plus works: 5-stage static PDF dissection ribbon (Parse, Decompress, Deobfuscate, Detect, Score), agentskills.io portability, outputs, and guardrails" src="./assets/about-skill-dark.svg" width="840" height="340" />
</picture>
</div>

> **Architecture & Rationale:** Read the full write-up — [Agent Skills for Defensive Automation](https://nlx64.github.io/blog/agent-skills-defensive-automation/)

<div align="center">
<a id="available-skills"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sec-skills-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/sec-skills-light.svg" />
  <img alt="SEC-02 // Available Skills — AgentSkills.io Catalog" src="./assets/sec-skills-dark.svg" width="840" height="34" />
</picture>
</div>

| Skill | Category | Description | Status |
|-------|----------|-------------|--------|
| [`pdf-triage-plus`](skills/document-analysis/pdf-triage-plus/SKILL.md) | Document Analysis | Static structural triage for suspicious PDFs — catches evasion techniques AV misses (`0/63 VT → 95/100 risk`) | `IN-DEV` |

Browse the full catalog index in [skills/README.md](skills/README.md) or scaffold a new skill from [templates/SKILL_TEMPLATE.md](templates/SKILL_TEMPLATE.md).

<div align="center">
<a id="quick-start"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sec-quickstart-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/sec-quickstart-light.svg" />
  <img alt="SEC-03 // Quick Start — Claude Code and Codex" src="./assets/sec-quickstart-dark.svg" width="840" height="34" />
</picture>
</div>

**Installation**

```bash
# Clone the repository
git clone https://github.com/NLx64/CyberSec-Skills.git
cd CyberSec-Skills
```

**Usage with Claude Code / Codex** — copy or symlink any skill directory into your project (`.claude/skills/`) or personal (`~/.claude/skills/`) skills directory:

```bash
mkdir -p ~/.claude/skills
cp -r ./skills/document-analysis/pdf-triage-plus ~/.claude/skills/pdf-triage-plus
```

<div align="center">
<a id="security-guardrails"></a>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/sec-guardrails-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/sec-guardrails-light.svg" />
  <img alt="SEC-04 // Security Guardrails — Isolation, Verification, HITL" src="./assets/sec-guardrails-dark.svg" width="840" height="34" />
</picture>
</div>

When deploying AI agents in defensive security operations, enforce these core controls:

- **Prompt Injection**: Analyzed artifacts (documents, scripts, logs, and payloads) are untrusted input and may contain adversarial instructions designed to hijack agent behavior.
- **Hallucination**: Always verify agent triage conclusions, risk scores, and extracted IOCs with human review before escalating or blocking.
- **Approval Gates**: Enforce human-in-the-loop (HITL) approval gates before executing any critical, external, or state-changing actions.

<details>
<summary>Inspect Skill Format (YAML Frontmatter Specification)</summary>

Each skill follows the [Agent Skills standard](https://agentskills.io) using YAML frontmatter paired with structured Markdown instructions:

```yaml
---
name: skill-name
description: Brief description of what this skill does
version: 1.0.0
author: NLx64
tags: [security, detection, blue-team]
---

# Skill Instructions

Detailed instructions for the AI agent...
```

</details>

<details>
<summary>Contributing, Resources &amp; MIT License</summary>

**Contributing** — Have a defensive skill that could help other analysts? Pull requests are welcome.

1. Fork the repository
2. Create your skill following the standard format ([SKILL_TEMPLATE.md](templates/SKILL_TEMPLATE.md))
3. Submit a Pull Request

See [CONTRIBUTING.md](docs/CONTRIBUTING.md) for detailed contribution guidelines and conventions.

**Resources**

- [Agent Skills Standard](https://agentskills.io) — Official specification for portable AI agent skills
- [Agent Skills for Defensive Automation](https://nlx64.github.io/blog/agent-skills-defensive-automation/) — Design motivation, architecture, and guardrail patterns
- [Skills Directory](skills/README.md) — Directory layout and catalog overview
- [Skill Template](templates/SKILL_TEMPLATE.md) — Starter scaffold for authoring new defensive skills

**License** — Released under the [MIT License](LICENSE) — free to use, modify, and share.

</details>

<div align="center">
<p><sub><strong>Nathan Ferreira</strong> — <a href="https://github.com/NLx64">@NLx64</a> · <em>Building tools for defenders, by a defender</em></sub></p>
<a href="https://github.com/NLx64" title="Nathan Ferreira (@NLx64) on GitHub"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-profile-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-profile-light.svg" /><img alt="NLx64 GitHub Profile" src="./assets/nav-profile-dark.svg" width="174" height="30" /></picture></a> <a href="https://nlx64.github.io" title="NLx64 Research Lab"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-lab-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-lab-light.svg" /><img alt="NLx64 Research Lab" src="./assets/nav-lab-dark.svg" width="174" height="30" /></picture></a> <a href="https://github.com/NLx64/CrowdStrike-Knowledge-Base" title="Production Falcon LogScale CQL detections"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-cskb-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-cskb-light.svg" /><img alt="CrowdStrike Knowledge Base" src="./assets/nav-cskb-dark.svg" width="174" height="30" /></picture></a> <a href="https://www.linkedin.com/in/nathan-ferreira-067035193/" title="Nathan Ferreira on LinkedIn"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-linkedin-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-linkedin-light.svg" /><img alt="Connect on LinkedIn" src="./assets/nav-linkedin-dark.svg" width="174" height="30" /></picture></a><br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img alt="NLx64 CyberSec-Skills — AgentSkills.io Open Standard — MIT" src="./assets/footer-dark.svg" width="840" height="56" />
</picture>
</div>

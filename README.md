# Skills

Some LLM skills for (mostly) personal use. You are free to use them as you wish to treat these as starting point to create your own skills.

## Install

```bash
# List skills in this repository
npx skills add hari31416/skills --list

# Install specific skills
npx skills add hari31416/skills --skill interactive-article-skill
npx skills add hari31416/skills --skill project-defaults

# Install a skill with spaces in the name (must be quoted)
npx skills add hari31416/skills --skill "Skill With Spaces"

# Install to specific agents
npx skills add hari31416/skills -a claude-code -a opencode

# Non-interactive installation (CI/CD friendly)
npx skills add hari31416/skills --skill interactive-article-skill -g -a claude-code -y

# Install all skills from this repo to all agents
npx skills add hari31416/skills --all

# Install all skills to specific agents
npx skills add hari31416/skills --skill '*' -a claude-code

# Install specific skills to all agents
npx skills add hari31416/skills --agent '*' --skill interactive-article-skill
```

## Available Skills

- **Interactive Article Skill:** Inspired by [The unreasonable effectiveness of HTML](https://thariqs.github.io/html-effectiveness/) and my desire to quickly create interactive articles, this skill allows you to generate HTML content with embedded JavaScript and CSS. It can be used to create interactive tutorials, demonstrations, or any content that benefits from interactivity. Some of the articles that I have generated using this skills are deployed here: [Interactive Articles](https://notes.hari31416.in/).
- **Codebase Dossier Skill:** In the era of vibe coding, where developers often jump into new codebases very quickly, this skill helps create a comprehensive multi-file Markdown dossier for agentic AI codebases focusing on key aspects such as architecture, onboarding, technical deep dives, and unique features. The skill also teaches how to generated standloane markdown and PDF file from the article-content, which can be used for interview preparation, onboarding, or sharing insights about the codebase with others. (Some functionalities requures `pandoc` to be installed locally)
- **kagglex Skill:** Enables agents to package local Python code, standalone scripts, or packages and execute them on Kaggle cloud GPUs (Nvidia T4 x2, P100) or TPUs (v3-8). Supports real-time log streaming, multi-GPU training with torchrun, Kaggle dataset management, artifact downloads, and interactive REPL execution on running Kaggle notebooks via Jupyter proxy URL.
- **[Project Defaults](project-defaults/SKILL.md):** Sets project guidelines for Python/FastAPI/Pydantic, uv, Black and mypy; React/TypeScript/Vite with pnpm; PostgreSQL, SQLAlchemy and Alembic; and optional admin/user JWT authentication. Covers private environment configuration, Makefile commands, host-run development, fully containerized production, and JSON structured application logs. Adds components according to project requirements and supports setup or review of existing projects.
- **[Adopt Guardrails](adopt-guardrails/SKILL.md):** A guide for adding AI guardrails and governance (PII, prompt injection and safety checks, tool policy, audit, erasure, DPDP and CERT-In documents) to an LLM chatbot, RAG app or agent. It lays out the options per layer, helps you choose, and uses [guardrail-lab](https://github.com/Hari31416/guardrail-lab) as a worked example and a source of adapters.
- **[System Evolution Viz](system-evolution-viz/SKILL.md):** Builds a standalone interactive HTML observatory showing how a repository evolved over commits and time, with fixed-ring module dependencies (parsed imports vs. declared links), a time-binned commit velocity river, interval-packed branch merge swimlanes, snapshot compare mode, guided story tour, and an in-page visual guide modal.

## License

MIT, see [LICENSE](LICENSE).

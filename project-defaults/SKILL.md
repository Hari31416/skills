---
name: project-defaults
description: Apply the preferred stack and engineering conventions when starting or scaffolding a project, choosing project infrastructure, reviewing an existing setup, or explicitly asked to use project defaults. Covers Python/FastAPI/Pydantic, React/TypeScript/Vite, development and production Docker, configuration, migrations, and optional JWT user management. Adapt the components to the project and preserve established patterns in existing repositories.
---

# Project defaults

Select components according to the project's requirements. Explicit user requirements take precedence. Preserve the current repository's established patterns unless a change is requested.

## Determine the work

1. Inspect the repository, its working instructions, manifests, commands and configuration before changing it. Identify whether this is a new project, existing project, or empty directory.
2. Infer the project type and required capabilities from the request: Python library/CLI, API service, browser app, or full-stack application. Include a frontend, database, storage, worker or user management only when the requirements call for it. Ask about material ambiguity while continuing independent work.
3. Apply the requested mode:
   - **Setup:** create or update the concrete project files and verify the resulting workflow. Choose routine details autonomously from the defaults below.
   - **Review:** inspect and report relevant gaps, their effects and suggested changes. Modify files when asked to fix them.
   - **Invocation without a task:** establish that these preferences apply and ask what the user wants to build. When project context already establishes the task, continue it.
4. State consequential choices briefly. Ask only when requirements conflict or a decision would materially affect product behavior. Resolve choices already covered here without repeatedly seeking confirmation.

## Stack

| Area             | Default                                                                  | Apply when                                                       |
| ---------------- | ------------------------------------------------------------------------ | ---------------------------------------------------------------- |
| Python           | uv, pyproject.toml, committed uv.lock, Black, standard logging, mypy     | Python projects                                                  |
| API              | FastAPI, Uvicorn, Pydantic request/response models and pydantic-settings | Python HTTP services                                             |
| Frontend         | pnpm, TypeScript, React, Vite, Tailwind, shadcn components               | A browser UI is needed                                           |
| Database         | PostgreSQL, SQLAlchemy, Alembic                                          | Persistent relational application data is needed                 |
| Smaller database | SQLite with SQLAlchemy/Alembic                                           | The user explicitly chooses a small local app or requests SQLite |
| User management  | Admin/user roles, JWT bearer authentication, strong password hashing     | Accounts are requested or required                               |
| Local commands   | Root Makefile                                                            | Projects with recurring setup, development or quality commands   |
| Infrastructure   | Docker Compose                                                           | The selected application needs containerized services            |

Python/FastAPI/Pydantic is the backend default. Use a different backend stack when the user requests it or an existing project establishes it. Keep optional packages out until a requirement justifies them.

Choose supported, compatible runtime and package versions for the project. Record Python constraints, the frontend runtime requirement and package-manager version. Use existing pins when present. Commit dependency lockfiles and install with `uv sync --locked` and `pnpm install --frozen-lockfile` after generating the initial locks. Use `uv run` for Python commands; use locked execution for reproducible workflows.

Write explicit parameter and return type annotations for Python functions and methods, including `-> None` where appropriate, and annotate class attributes. Use typed models, dataclasses or TypedDict for structured data; keep `Any` and type-check suppression narrow and justified. Use TypeScript types for public contracts and component props, retaining inference for straightforward local values.

Run mypy for Python and TypeScript checking for frontend code. Prefer strict checks for new application modules; scope exceptions to dependencies that need them. Respect an existing repository's type-checking tool rather than adding a competing tool. Use pytest for Python tests and appropriate frontend tests. Ruff may supplement Black for linting when useful; keep formatting responsibility clear.

## Project shape

For a full-stack app, use `backend/`, `frontend/`, `infra/`, `scripts/`, a root Makefile, README, AGENTS.md, `.env.example` and `.gitignore`. Keep backend tests and migrations with the backend. Use `src/<package>/` and tests for a Python package when that better fits the task. Match established layouts in existing projects.

Add UI controls only when they perform a useful action or communicate relevant state. Use shadcn as a component foundation, keeping the design appropriate to the product.

## Development and production

Run application services on the host for development, using reload and local virtual environments. Compose runs development infrastructure such as PostgreSQL. Load a single root environment file consistently across tools.

For deployable application services, also provide a fully containerized production configuration covering the selected API, frontend, workers and required infrastructure. A library or CLI does not acquire a production server architecture merely because this skill is active.

Read [deployment.md](references/deployment.md) when implementing or reviewing application Docker, Compose, service lifecycle or production commands. Finish this work only when development and production configurations agree on service names, networking, ports, environment inputs and startup ordering. Preparing production configuration does not authorize deployment.

## Configuration

Keep one private root `.env` and one committed `.env.example`. Describe required values and safe nonsecret defaults in the template. Generate missing local credentials through `scripts/configure_env.py`, using the standard library so it can run before dependency installation.

Read [configuration.md](references/configuration.md) before implementing or reviewing configuration generation. Follow its preservation, validation and private-write rules. Use generic project names, variables and paths derived from the current repository. Include only secrets and settings needed by the selected components.

## Database and migrations

Use SQLAlchemy and Alembic for application persistence. Create versioned migrations, run them as an explicit bootstrap/deployment step, and record schema history. Add new migrations for subsequent changes. Review autogenerated migrations before applying them. Existing alternative migration systems can remain when following established patterns.

Separate the migration role from the runtime application role. Give the migration role the privileges needed for schema changes and the application role only the required runtime data privileges. Scope privileges for future objects as well as existing ones. Keep privileged credentials out of the runtime API container. Provide a documented way to provision these roles, using bootstrap credentials only for provisioning.

Keep the role model generic: migration and application roles are sufficient defaults. Workload-specific roles, schemas, vector extensions and data pipelines require their own project requirements.

Wait for database readiness before provisioning and migration. Serialize potentially concurrent migration/bootstrap operations and fail clearly on errors. Verify both fresh initialization and an upgrade preserving existing records. Avoid destructive schema reset as part of routine startup.

## Optional user management

When accounts are needed, use JWT bearer tokens and admin/user roles. Scope ordinary records to their owning user by default; add shared resources only when the product needs them. Authentication alone does not enforce ownership.

Read [authentication.md](references/authentication.md) for bootstrap, password handling, JWT validation and authorization requirements. Use a maintained JWT library and make browser token storage a deliberate implementation choice. The default does not require opaque cookie sessions, shared workspaces, SSO or a super-admin tier.

## Commands and developer experience

Expose a root Makefile with a documented command contract. Implement only applicable targets and make their order explicit:

| Target                                               | Contract                                                                                |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `help`                                               | List commands and relevant endpoints                                                    |
| `configure`                                          | Reconcile private local configuration                                                   |
| `setup`                                              | Configure and install locked dependencies                                               |
| `up` / `down`                                        | Start/stop development infrastructure while retaining data                              |
| `bootstrap`                                          | Wait for infrastructure, provision roles, migrate, and create initial admin if required |
| `migrate`                                            | Apply pending database migrations                                                       |
| `dev`                                                | Run host application services in the foreground with coordinated shutdown               |
| `start` / `stop` / `restart`                         | Manage host application services in the background, including startup steps and logs in `logs/`    |
| `status` / `health`                                  | Check tracked processes and service readiness                                           |
| `logs` and service log targets                       | Follow files in `logs/`, including per-service log targets                                                        |
| `prod-build` / `prod-up` / `prod-down` / `prod-logs` | Build and manage the fully containerized production configuration                       |
| `format` / `lint` / `typecheck` / `test` / `check`   | Run applicable quality checks                                                           |

Make `check` run formatting checks, linting when configured, type checking and deterministic tests. Include frontend build validation where applicable. Keep tests needing infrastructure or paid/external services explicit and separate.

Use tracked PIDs/process groups and identity checks for background apps. Shut down gracefully before forcing termination; target only processes belonging to the project. Write private local runtime metadata to ignored `.run/`. Create the ignored root `logs/` directory before starting background services and capture each service's stdout/stderr in its own file, such as `logs/backend.log` and `logs/frontend.log`. Make log targets follow these files. Separate destructive reset commands from stop commands and label their data loss.

Prefer JSON structured application logs, with one JSON object per line. For Python, use standard logging with a JSON formatter; use structlog when it simplifies structured context. Include a UTC timestamp, severity, service/logger, event or message, and request/job identifiers when applicable. Preserve exception details as structured fields. Keep levels configurable and exclude secrets and sensitive request bodies. Capture third-party development-tool output as emitted; it need not be JSON. Containers emit application JSON logs to stdout/stderr for the container runtime to collect. Provide lightweight liveness and dependency-aware readiness checks for services.

## Pre-commit hooks

Use `pre-commit` in Git repositories and commit `.pre-commit-config.yaml`. Include Black for Python, applicable lint checks, trailing-whitespace and end-of-file checks, YAML validation, and secret/private-key detection. Pin remote hook revisions and keep checks relevant to the files and languages present.

Run Python type checking through the project's uv-managed environment and frontend checks through pnpm so hooks use the same dependencies and configuration as development and CI. For whole-project checks such as mypy, use a local hook with an explicit working directory and `pass_filenames: false`; scope it to relevant file changes. Configure checks to use installed, locked dependencies instead of installing packages or generating lockfiles during a commit.

Install hooks during development setup once dependencies are available, using `uv run --locked pre-commit install` for uv-managed projects or the equivalent configured tooling. Include pre-commit in the project's development dependencies. Provide `make hooks` for installation and `make pre-commit` for `pre-commit run --all-files`. Document both commands. Keep fast formatting, linting, typing and secret checks in the commit workflow; run the full deterministic suite through `make check` and CI, with infrastructure and external-service tests remaining explicit.

## Repository conventions

Ignore `.env`, environment variants containing secrets, virtual environments, generated runtime data, logs and PIDs. Keep `.env.example`, source templates and lockfiles tracked. Document first setup, configuration, migration, development, quality checks and containerized production use in README. Record project-specific working conventions in AGENTS.md.

When committing, use:

```text
<type>(<scope>): <subject>

- Optional details.

Optional issue references or breaking-change notes.
```

Types: `chore`, `docs`, `feat`, `fix`, `refactor`, `style`, `test`. Scopes: `backend`, `frontend`, `infra`, `general`. Keep the subject at most 50 characters. Commit when requested or required by the project workflow.

## Completion

Verify the capabilities actually implemented: locked installs, formatting and type checks, installed hooks and a successful all-files pre-commit run where configured, relevant tests, production configuration validation, fresh migrations and safe repeated setup. Test repeated environment generation with synthetic credentials. Run infrastructure-dependent checks when the services are available and authorized. Report checks not run and the concrete reason rather than claiming unverified success.

Finish with the selected stack, relevant commands, files changed and validation results. Keep unresolved product decisions explicit. Document all required dependencies and configuration within the project.

# Host development and containerized production

## Development

Use a project-scoped Compose configuration for infrastructure and host-run application services. Bind development infrastructure to loopback by default, use configurable ports, named persistent volumes and readiness checks. Check port availability and allow port overrides.

Host applications connect through published host ports. Containerized applications connect through Compose service names and internal ports. Configure those addresses explicitly rather than reusing `127.0.0.1` inside a production container.

Keep application setup separate from infrastructure startup, and infrastructure startup separate from schema bootstrap. A full-stack start command can orchestrate them in order. Foreground development should stop all its children on interruption. Background commands should track the project's process identities rather than kill arbitrary listeners or every process named `vite`.

## Production

Provide a production Compose configuration and application Dockerfiles for every deployable service selected by the project. Separate development and production configuration explicitly, for example `infra/compose.dev.yaml` and `infra/compose.prod.yaml`, or a documented base-plus-overrides layout.

- Build backend images using locked dependencies; include only runtime dependencies and required system packages. Run application processes as a non-root user where feasible.
- Build frontend assets in a build stage with pnpm's frozen lockfile and serve the resulting assets through a production web server. Configure SPA routing and `/api` routing where the frontend needs them.
- Run production applications without source bind mounts, reload flags, development servers or Vite preview.
- Use `.dockerignore` to exclude `.env`, secrets, virtual environments, node_modules, local data and logs.
- Select compatible image versions explicitly and pin them in the project.
- Use service readiness checks, suitable restart policies, persistent volumes and a documented public entry point. Keep databases and internal services private unless exposure is deliberately required.
- Provision database roles, run migrations once under concurrency control, and bootstrap the initial admin if needed before admitting application traffic. Use an explicit one-shot job or documented ordered commands.
- Inject secrets at runtime through the deployment's chosen mechanism. Keep production-specific settings separate from local development values and require operator-provided credentials. Keep production secret files private and untracked if files are the chosen mechanism.
- Emit JSON structured application logs to stdout/stderr in containers. Document where persistent data lives and how deployment operators back it up and restore it.

Validate Compose interpolation using synthetic settings, inspect Dockerfiles, and build or smoke-test images when the environment permits. Avoid exposing resolved real secrets through `docker compose config` output. Provide production commands and documentation; deploy only when the user requests it.

# Configuration generation and loading

Implement a private environment configurator with project-specific variable names, database roles, schema names and configurable ports.

## Inputs and precedence

Resolve the repository root from the script location. Read `.env.example` and existing `.env`; accept an explicit root argument for testing if useful. Preserve existing configured values and valid custom keys absent from the template. Fill missing values from generated candidates or template defaults. Treat an empty generated-secret field as missing; keep intentionally empty optional settings empty.

Resolve nonsecret settings before deriving dependent values. Generated database URLs must use the resolved database host, port and name, including customized template defaults. Encode URL components correctly. Keep distinct host and production-container connection addresses where necessary.

Preserve explicit custom URLs. If changing host, port or database name conflicts with an existing URL, report the mismatch and require an explicit regeneration/update choice. Do not silently discard configured credentials. Runtime process-environment overrides may take precedence, but document how this interacts with file generation; avoid adopting shell secrets into files implicitly.

## Private and repeatable writes

- Use `secrets` for missing JWT signing keys, bootstrap passwords and database credentials when those components are selected. Generate encryption keys only if encryption is part of the project.
- Retain existing keys across runs. Routine setup never rotates credentials or encryption keys.
- Use a well-defined dotenv format and tested parser/writer, or implement and document a deliberately limited format. Preserve or correctly serialize spaces, quotes, `#`, `=`, dollar signs and empty values. Reject unsupported multiline syntax clearly.
- Load dotenv through appropriate parsers in Python and Vite. Pass Compose its environment file explicitly. Prefer a launcher that supplies parsed variables over Make `include` or shell sourcing, which use different grammars and can interpret data as code.
- Create a temporary file in the destination directory with mode `0600` before writing any secrets, flush it, and atomically replace the target. Serialize concurrent configuration writes where concurrent setup is possible.
- Print variable names needing attention and the private file location, without values. Ensure secrets are excluded from Git, image build contexts, generated examples, validation errors and logs.
- Never regenerate a missing encryption key as if existing encrypted records were unaffected. Document backup/rotation implications when encryption is implemented.

## Consumers

Use a typed `Settings` class with pydantic-settings and an absolute root `.env` path. Validate required secrets, ports, connection settings, pool bounds and resource limits relevant to the app. Use `SecretStr` and hide input values in validation errors. Fail startup clearly when required values are missing or invalid. Check safe non-development settings when the application has an environment mode.

Point Vite's environment directory at the root. Only public frontend settings use `VITE_*`; keep signing keys, provider API keys and database credentials server-side. Use a development `/api` proxy when appropriate. Treat frontend environment values as build-time public inputs and document how production builds receive them.

Pass only required settings to each production container. The runtime API gets its application database URL, not bootstrap or migration credentials. The migration job gets its own role. Object storage, database servers and other infrastructure receive only their relevant settings.

## Verification

Use temporary synthetic files. Verify first creation, stable reruns, retained custom/provider settings, newly added template keys, blank required-secret replacement, special-character round trips, template-derived URLs, mismatch detection and private permissions. Include malformed-input and interrupted-write behavior as appropriate. Never use real project secrets in tests.

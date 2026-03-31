---
name: postgresql-psql-best-practices
description: Enforces secure, deterministic, and non-interactive usage of the PostgreSQL psql client in coding agents, including proper credential handling and structured output / Refuerza un uso seguro, determinista y no interactivo del cliente psql de PostgreSQL en agentes de código, incluyendo manejo correcto de credenciales y salida estructurada
license: MIT
compatibility: opencode
metadata:
  audience: coding-agents
  database: postgresql
  extension: postgis
---

# PostgreSQL psql Best Practices

## Purpose
Use this skill when an agent must run `psql` safely, predictably, and without interaction.

## Core Rules
- Never expose passwords in command arguments, URLs, logs, or output.
- Always use PostgreSQL environment variables: `PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER`, `PGPASSWORD`.
- Prefer inline credentials over global exports.
- Always run `psql` in non-interactive mode with `-c` or `-f`.
- Always include `-v ON_ERROR_STOP=1`.
- Prefer machine-readable output with `-t -A` and, when useful, `-F`.
- Avoid `SELECT *`; prefer explicit columns.
- Keep queries bounded and deterministic.
- Do not use prompts, editors, or interactive shells.

## Safe Pattern
```bash
PGHOST=localhost \
PGPORT=5432 \
PGDATABASE=mydb \
PGUSER=myuser \
PGPASSWORD=mysecret \
psql -v ON_ERROR_STOP=1 -t -A -F"," -c "SELECT id, name FROM users LIMIT 100;"
```

## Required Flags
- `-v ON_ERROR_STOP=1` → fail fast on SQL errors
- `-t` → tuples only
- `-A` → unaligned output
- `-F","` → stable separator for parsing
- `-c` or `-f` → non-interactive execution

## Forbidden
```bash
psql postgresql://user:password@host:5432/db
psql
```

## PostGIS Notes
- Ensure PostGIS exists when needed:
```sql
CREATE EXTENSION IF NOT EXISTS postgis;
```
- Spatial queries should be bounded, explicit, and deterministic.
- Prefer stable output formats such as `ST_AsText(...)` when text output is needed.

## PostGIS Example
```bash
PGPASSWORD=secret psql -v ON_ERROR_STOP=1 -t -A -c \
"SELECT ST_AsText(ST_Buffer(ST_Point(0,0), 1));"
```

## Debugging
Use only when necessary:
- `-e` to echo queries
- `-a` to echo all input

Do not enable debugging if it could expose sensitive SQL or secrets.

## Agent Checklist
1. Set credentials with env vars only.
2. Run `psql` with `-v ON_ERROR_STOP=1`.
3. Use `-c` or `-f`, never interactive mode.
4. Produce parseable output with `-t -A` and optional `-F`.
5. Keep SQL explicit, bounded, and deterministic.

## Agent Summary
Run `psql` non-interactively, fail fast, keep credentials in environment variables, and return structured output. Never embed passwords in URLs or use interactive sessions.

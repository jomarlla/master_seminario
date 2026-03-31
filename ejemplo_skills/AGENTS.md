# Agent Skills Index

When working on this project, load the relevant skill(s) BEFORE writing any code.

## How to Use

1. Check the trigger column to find skills that match your current task
2. Load the skill by reading the SKILL.md file at the listed path
3. Follow ALL patterns and rules from the loaded skill
4. Multiple skills can apply simultaneously

## Skills

| Skill | Trigger | Path |
|-------|---------|------|
| `postgres-postgis-create-from-sql` | Use this skill when the user asks to create a PostgreSQL/PostGIS table or view from a SQL query. Usa esta skill cuando el usuario pida crear una tabla o vista en PostgreSQL/PostGIS a partir de una consulta SQL. | [`.opencode/skills/postgres-postgis-create-from-sql/SKILL.md`]
| `postgis-fix-geometry-column` | Wixes a PostGIS geometry column by creating a new multi geometry column in the same SRID to repair invalid polygon geometries and non-simple linear geometries without overwriting the original data / Arregla una columna de geometría de PostGIS creando una nueva columna multi en el mismo SRID para reparar geometrías poligonales no válidas y geometrías lineales no simples sin sobrescribir el dato original. | [`.opencode/skills/postgis-fix-geometry-column/SKILL.md`] 
| `postgresql-psql-best-practices` | Enforces secure, deterministic, and non-interactive usage of the PostgreSQL psql client in coding agents, including proper credential handling and structured output / Refuerza un uso seguro, determinista y no interactivo del cliente psql de PostgreSQL en agentes de código, incluyendo manejo correcto de credenciales y salida estructurada. | [`.opencode/skills/postgresql-psql-best-practices/SKILL.md`]

---
name: postgis-fix-geometry-column
description: Fixes a PostGIS geometry column by creating a new multi geometry column in the same SRID to repair invalid polygon geometries and non-simple linear geometries without overwriting the original data / Arregla una columna de geometría de PostGIS creando una nueva columna multi en el mismo SRID para reparar geometrías poligonales no válidas y geometrías lineales no simples sin sobrescribir el dato original
license: MIT
compatibility: opencode
metadata:
  audience: coding-agents
  database: postgresql
  extension: postgis
---

# PostGIS Geometry Fix (non-destructive)

## Purpose
Repair a PostGIS geometry column **without modifying the original** by writing results into a new column.

## Core Rules
- Never overwrite the original geometry column.
- Always create a new column.
- Output must be MULTI type:
  - Polygon/MultiPolygon → MultiPolygon
  - LineString/MultiLineString → MultiLineString
- Always keep the same SRID.

## Inputs to detect
- schema_name
- table_name
- source_geom_column
- target_geom_column
- geometry type
- srid
- primary key (if available)

## Flow
1. Inspect type + SRID
2. Count problematic rows
3. Create new column (multi type)
4. Update with fixed geometry
5. Validate results
6. (Optional) Create spatial index

## Polygon Fix (invalid geometries)
Use when `NOT ST_IsValid(geom)`

```sql
ALTER TABLE {schema}.{table}
ADD COLUMN {target} geometry(MultiPolygon, {srid});

UPDATE {schema}.{table}
SET {target} = CASE
  WHEN {source} IS NULL THEN NULL
  ELSE ST_Multi(
    ST_CollectionExtract(
      ST_MakeValid({source}), 3
    )
  )
END;
```

Validation:
```sql
SELECT COUNT(*) FROM {schema}.{table}
WHERE {target} IS NOT NULL AND NOT ST_IsValid({target});
```

## Line Fix (non-simple geometries)
Use when `NOT ST_IsSimple(geom)`

```sql
ALTER TABLE {schema}.{table}
ADD COLUMN {target} geometry(MultiLineString, {srid});

UPDATE {schema}.{table}
SET {target} = CASE
  WHEN {source} IS NULL THEN NULL
  ELSE ST_Multi(
    ST_CollectionExtract(
      ST_UnaryUnion({source}), 2
    )
  )
END;
```

Validation:
```sql
SELECT COUNT(*) FROM {schema}.{table}
WHERE {target} IS NOT NULL AND NOT ST_IsSimple({target});
```

## Checks
- Compare before vs after
- Count NULL and empty results

```sql
SELECT COUNT(*) FROM {schema}.{table}
WHERE {target} IS NOT NULL AND ST_IsEmpty({target});
```

## Optional Index
```sql
CREATE INDEX {table}_{target}_gix
ON {schema}.{table}
USING GIST ({target});
```

## Notes
- Repairs may split geometries → always MULTI output.
- Functions may change structure.
- Batch updates for large tables.

## Agent Summary
Create a new MULTI geometry column with same SRID. Fix polygons with ST_MakeValid + ST_CollectionExtract(3). Fix lines with ST_UnaryUnion + ST_CollectionExtract(2). Always validate.

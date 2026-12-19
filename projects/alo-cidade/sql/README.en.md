# SQL queries — Alô, Cidade!

[Português](README.md) · [English case study](../README.en.md)

This directory contains queries already run and checked, plus additional queries prepared for MySQL 8. The status distinguishes completed checks from work still pending.

| File | Demonstrates | Validation status |
|---|---|---|
| `00_checklist_recebimento.sql` | Schema metadata, volume, dates, times, missing values, requests and categories | Read-only initial script; partial audit |
| `01_perfil_e_qualidade.sql` | Counts, `CASE`, missing values | Validated |
| `02_duplicidades.sql` | CTEs, data grain, `SHA2`, `JSON_OBJECT` | Validated |
| `03_datas_horarios.sql` | `STR_TO_DATE`, `TRIM`, `REGEXP` | Validated |
| `04_heatmap.sql` | CTEs, `JOIN`, aggregation and normalization | Validated |
| `05_distribuicao_temporal.sql` | `HOUR`, `DAYOFWEEK`, `ELT`, `DISTINCT` | Validated |
| `06_window_functions_auditoria.sql` | `ROW_NUMBER()`, `COUNT() OVER`, request reconciliation | Reproduced on a local CSV copy; MySQL 8 syntax prepared |
| `07_morcegos_geografia_horarios.sql` | Geographic filtering, `ROW_NUMBER()`, time distributions and per-thousand request rates | Reproduced on a local CSV copy; MySQL 8 syntax prepared |

**Execution:** use MySQL 8 and a compatible `modulosql.chamados156` table; adjust the schema name if needed. Run read-only statements individually in your SQL editor (in DBeaver, select the full statement before pressing `Ctrl + Enter`).

The aggregated export from `04_heatmap.sql` was used to generate the charts. No queries that change the original table are included. Results from the final two scripts were checked against the complete CSV copy in a local SQL database, without reconnecting to the original MySQL server. SQL identifiers and filenames remain in Portuguese because they match the source schema.

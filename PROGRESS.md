# Bitácora de avance — Data Engineering con SQL

> **Proyecto:** `student-data-engineering-sql`
> **Última actualización:** 2026-12-13
> **Estado actual:** Nivel 0 completado. Listo para empezar el Nivel 1.

## Resumen del roadmap

| Nivel | Tema | Estado | Fecha |
|---|---|---|---|
| 0 | Fundamentos conceptuales | ✅ Completado | 2026-12-13 |
| 1 | Conexión y SQL básico | ⬜ Pendiente | — |
| 2 | SQL intermedio: JOINs | ⬜ Pendiente | — |
| 3 | SQL analítico | ⬜ Pendiente | — |
| 4 | SQL avanzado: DDL, DML y MERGE | ⬜ Pendiente | — |
| 5 | SQL experto: operaciones y rendimiento | ⬜ Pendiente | — |
| 6 | SQL más allá de SELECT | ⬜ Pendiente | — |

---

## Nivel 0 — Fundamentos conceptuales

**Objetivo:** cuenta de Snowflake activa, warehouse configurado y primer query sobre datos a escala.
**Nota:** este nivel se trabaja en Snowsight (interfaz web). No usa notebooks ni archivos del repo.

### Pasos

| Paso | Estado | Evidencia |
|---|---|---|
| 1 — Crear cuenta y entrar a Snowsight | ✅ | Cuenta Standard verificada, credenciales guardadas y account identifier anotado |
| 2 — Configurar warehouse | ✅ | `COMPUTE_WH` en `XSMALL`, `AUTO_SUSPEND = 120`, `AUTO_RESUME = TRUE` |
| 3 — Explorar el dataset | ✅ | `SNOWFLAKE_SAMPLE_DATA` con schemas `TPCH_SF1`, `TPCH_SF10`, `TPCH_SF100` y las 8 tablas TPC-H |
| 4 — Queries de negocio | ✅ | Muestra de `CUSTOMER` y agregación por `c_mktsegment` con conteo y saldo promedio |
| 5 — Escala + Query Profile | ✅ | `COUNT(*)` sobre `TPCH_SF100.CUSTOMER` (~15 M) en menos de 2 s; árbol de ejecución revisado |
| 6 — Checklist de cierre | ✅ | Los 5 ítems del material completados |

### Checklist de cierre

- [x] `COMPUTE_WH` existe y está con auto-suspend a 2 minutos
- [x] Ejecuté `SHOW DATABASES LIKE '%sample%'` y vi `SNOWFLAKE_SAMPLE_DATA`
- [x] Ejecuté `SELECT COUNT(*)` sobre `TPCH_SF100.CUSTOMER` (~15 M en menos de 2 s)
- [x] Revisé el Query Profile de una query
- [x] Entiendo qué es el account identifier y dónde encontrarlo

### Notas de aprendizaje

- **Scale factor (SF):** multiplicador de tamaño del dataset. `SF1` ≈ 1 GB (150 k clientes), `SF10` ≈ 10 GB, `SF100` ≈ 100 GB (15 M clientes). Mismo esquema, más filas.
- **Costo de una consulta:** en un `COUNT(*)` el `TableScan` concentra casi todo el tiempo (~95 %) y el `Aggregate` es barato (~5 %). El cuello de botella está en leer datos.
- **Pruning ratio:** porcentaje de micro-particiones descartadas. Más pruning = menos datos leídos = mejor rendimiento.
- **Buenas prácticas:** X-Small, auto-suspend a 2 min, practicar en SF1 y usar SF100 solo para comparar rendimiento.

---

## Próximo: Nivel 1 — Conexión y SQL básico

Al regresar, empezar directamente aquí (teoría → checkpoint → plan → ejecución):

1. Configurar el entorno local: `.env`, `.venv/`, `requirements.txt`.
2. Conectarse a Snowflake desde Python en JupyterLab.
3. Primeros queries de SQL fundamentals sobre `SNOWFLAKE_SAMPLE_DATA`.
4. Comparar rendimiento entre `SF1` y `SF100`.

**Requisito para retomar:** la cuenta de Snowflake y el account identifier del Nivel 0.

---

## Cómo actualizar esta bitácora

- Marcar el nivel como completado al cerrar su checklist.
- Registrar fecha y evidencia breve de cada paso.
- Anotar solo decisiones, comandos relevantes y aprendizajes (sin credenciales ni secretos).

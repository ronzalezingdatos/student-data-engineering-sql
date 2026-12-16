# Bitácora de avance — Data Engineering con SQL

> **Proyecto:** `student-data-engineering-sql`
> **Última actualización:** 2026-12-16
> **Estado actual:** Nivel 1 en progreso (Fase 4 pendiente). Retomar en Práctica 4.

## Resumen del roadmap

| Nivel | Tema | Estado | Fecha |
|---|---|---|---|
| 0 | Fundamentos conceptuales | ✅ Completado | 2026-12-13 |
| 1 | Conexión y SQL básico | ⏳ En progreso | 2026-12-16 |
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

### Checklist de cierre (Nivel 0)

- [x] `COMPUTE_WH` existe y está con auto-suspend a 2 minutos
- [x] Ejecuté `SHOW DATABASES LIKE '%sample%'` y vi `SNOWFLAKE_SAMPLE_DATA`
- [x] Ejecuté `SELECT COUNT(*)` sobre `TPCH_SF100.CUSTOMER` (~15 M en menos de 2 s)
- [x] Revisé el Query Profile de una query
- [x] Entiendo qué es el account identifier y dónde encontrarlo

### Notas de aprendizaje (Nivel 0)

- **Scale factor (SF):** multiplicador de tamaño del dataset. `SF1` ≈ 1 GB (150 k clientes), `SF10` ≈ 10 GB, `SF100` ≈ 100 GB (15 M clientes). Mismo esquema, más filas.
- **Costo de una consulta:** en un `COUNT(*)` el `TableScan` concentra casi todo el tiempo (~95 %) y el `Aggregate` es barato (~5 %). El cuello de botella está en leer datos.
- **Pruning ratio:** porcentaje de micro-particiones descartadas. Más pruning = menos datos leídos = mejor rendimiento.
- **Buenas prácticas:** X-Small, auto-suspend a 2 min, practicar en SF1 y usar SF100 solo para comparar rendimiento.

---

## Nivel 1 — Conexión y SQL básico

**Objetivo:** proyecto local conectado a Snowflake desde JupyterLab, con consultas de negocio (`SELECT`, `WHERE`, `ORDER BY`, agregaciones).
**Modo:** manual, paso a paso con evidencia.

### Fases

| Fase | Estado | Evidencia |
|---|---|---|
| 1 — Preparar entorno | ✅ | `.venv` (Python 3.12.3), `requirements.txt`, `.env` (7 claves), `.gitignore`; imports de Snowflake/Jupyter ok |
| 2 — Conexión en JupyterLab | ✅ | `tutorial-jupyter.py` verificado; JupyterLab activo en `localhost:8888`; conexión a Snowflake confirmada y 3 consultas `SELECT` ejecutadas |
| 3 — Consultas básicas (prácticas 1-3) | ✅ | `SELECT/FROM`, `WHERE`, `ORDER BY/LIMIT` completados por el alumno |
| 4 — Agregaciones (prácticas 4-6) | ⏳ Pendiente | Práctica 4 (`alias`/`DISTINCT`) indicada; falta ejecutar y confirmar. Luego prácticas 5 (`COUNT/GROUP BY`) y 6 (`SUM/AVG/MIN/MAX/ROUND`) |

### Archivos del nivel en el workspace

- `tutorial-jupyter.py` (validación de entorno)
- `1-primer-select.py` (script de referencia)
- `level-1/notebooks/1-primer-select.ipynb`

### Próximo paso al retomar

1. Abrir `level-1/notebooks/4-alias-y-distinct.ipynb` (crearlo si no existe) y ejecutar: celda de conexión + alias con `AS` + `DISTINCT c_mktsegment` (esperado: 5 segmentos).
2. Continuar con práctica 5 (`5-contar-y-agrupar.ipynb`, `COUNT`/`GROUP BY`) y práctica 6 (`6-funciones-agregacion.ipynb`, `SUM/AVG/MIN/MAX/ROUND`).
3. Cerrar checklist del nivel 1 y actualizar esta bitácora.

---

## Cómo actualizar esta bitácora

- Marcar el nivel como completado al cerrar su checklist.
- Registrar fecha y evidencia breve de cada paso.
- Anotar solo decisiones, comandos relevantes y aprendizajes (sin credenciales ni secretos).

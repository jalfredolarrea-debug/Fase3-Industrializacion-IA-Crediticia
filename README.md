# Fase III. Industrialización de IA Crediticia

Proyecto académico de Gestión de Proyectos de
Inteligencia Artificial.

## Problema de negocio

Evaluar el potencial de una solución de machine learning
para identificar operaciones con riesgo crediticio alto,
incorporando controles de calidad, trazabilidad,
monitoreo y gobernanza.

## Alcance

Laboratorio experimental basado en datos históricos
públicos. No constituye un sistema bancario autorizado
ni utiliza información de clientes de BBVA.

## Arquitectura

Datos -> Random Forest -> FastAPI -> Frontend.

GitHub Actions integra pruebas, registro de modelos,
controles de autorización, monitoreo y despliegue
experimental mediante Docker Compose.

## Resultados verificados en Google Colab

| Indicador | Resultado |
|---|---:|
| Pruebas automatizadas | 262 |
| Aprobación | 100.00% |
| Versión MLflow local | 2 |
| Identidad SHA-256 | f3112a5d11ad |
| Alertas críticas simuladas | 2 |
| Throughput individual | 48.18 |
| Throughput batch | 7570.71 |
| Factor de mejora | 157.14x |
| Diferencia predictiva | 0.0 |
| Controles operativos aprobados | 9 |

## Gobernanza

- Entorno experimental: GO condicionado.
- Entorno productivo: NO-GO.
- Umbral histórico: 0.28.
- Revisión humana obligatoria.
- Sin promoción automática a producción.

## Reproducción

Ejecutar desde la raíz del repositorio:

    pip install -r requirements-ci.txt
    python -m pytest -q --junitxml=evidence/fase3/ci_pytest.xml
    python deployment/ci_quality.py
    python src/register_model.py
    python deployment/reconcile.py --environment sandbox
    python monitoring/monitor.py
    python monitoring/benchmark.py
    docker compose up -d --build --wait
    python deployment/smoke_test.py
    docker compose down

La reproducción del registro MLflow puede generar
nuevas versiones locales sin modificar el modelo.

## Auditoría del respaldo original

Ejecutar antes de regenerar evidencias:

    python src/auditar_entrega.py

## Organización

- src/: código fuente.
- tests/: pruebas automatizadas.
- data/: datos.
- artifacts/: modelo y metadatos.
- deployment/: configuración declarativa y controles.
- monitoring/: monitoreo, benchmark y runbook.
- registry/: manifiesto y registro local.
- evidence/: evidencias históricas y actuales.
- .github/workflows/: pipeline CI/CD.
- docs/: documentación técnica.
- portfolio/: presentación profesional.
- entrevista/: referencia al video.
- notebooks/: notebook ejecutado.

## Estado de validación

La ejecución en Colab se encuentra verificada.

La ejecución efectiva del workflow y el despliegue
Docker están pendientes de comprobarse en GitHub Actions.

## Restricciones

La optimización computacional no acredita una mejora
del desempeño predictivo ni autoriza el uso productivo.

El monitoreo de drift corresponde a escenarios
controlados de simulación.

La auditoría de integridad verifica la conservación
de los archivos incluidos en el manifiesto.

## Preparacion para GitHub

Python 3.13 y NumPy 2.2.6 fijados preventivamente; ejecucion remota pendiente. El notebook historico conserva las salidas originales; la variante reproducible no ha sido reejecutada integralmente. El registro SQLite historico se conserva como evidencia, con rutas de artefactos originales de Colab no portables.

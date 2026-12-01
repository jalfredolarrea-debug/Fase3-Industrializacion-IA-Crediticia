
# Fase III. Industrialización de IA Crediticia

## 1. Descripción del proyecto

Proyecto académico del Máster en Inteligencia Artificial de la Universidad Tecmilenio, correspondiente a la materia Gestión de Proyectos de Inteligencia Artificial.

El proyecto tiene como propósito evaluar la viabilidad técnica, operativa y estratégica de una solución de inteligencia artificial orientada a la identificación del riesgo crediticio.

Esta fase consolida los desarrollos anteriores mediante prácticas de MLOps, GitOps, integración y despliegue continuo, monitoreo, auditoría, optimización y gobernanza.

## 2. Alcance y restricciones

- Datos públicos del conjunto South German Credit.
- Modelo Random Forest.
- 1,000 registros históricos.
- 20 variables predictivas.
- Umbral de clasificación: 0.28.
- Entorno exclusivamente académico y experimental.
- Sin información de clientes ni documentación bancaria confidencial.

El despliegue experimental no constituye una autorización para utilizar el modelo en operaciones bancarias reales.

## 3. Arquitectura tecnológica

| Componente | Tecnología |
|---|---|
| Desarrollo y experimentación | Python / Google Colab |
| Modelo predictivo | Random Forest / scikit-learn |
| Backend | FastAPI |
| Frontend | Streamlit |
| Contenedores | Docker Compose |
| Control de versiones | Git / GitHub |
| Integración y despliegue continuo | GitHub Actions |
| Registro de modelos | MLflow |
| Integridad de artefactos | SHA-256 |
| Pruebas automatizadas | pytest / TestClient |
| Monitoreo | Population Stability Index |
| Optimización | Inferencia por lotes |

## 4. Resultados predictivos históricos

| Indicador | Resultado |
|---|---:|
| Sensibilidad | 78.33% |
| Especificidad | 56.43% |
| ROC-AUC | 0.7588 |
| Falsos positivos | 61 |
| Falsos negativos | 13 |
| Umbral | 0.28 |

Los resultados corresponden al modelo previamente validado sobre una muestra de prueba de 200 registros.

La especificidad y las alertas exploratorias de equidad constituyen limitaciones pendientes de atención antes de considerar una implementación productiva.

## 5. Pipeline MLOps y GitOps

El pipeline automatizado comprende:

1. Recuperación del repositorio.
2. Configuración de Python.
3. Instalación de dependencias.
4. Ejecución de pruebas automatizadas.
5. Generación de evidencias de calidad.
6. Registro del modelo y artefactos.
7. Verificación de autorización experimental.
8. Verificación del bloqueo productivo.
9. Ejecución del monitoreo.
10. Validación de Docker Compose.
11. Despliegue experimental.
12. Verificación de servicios.
13. Conservación de registros.
14. Publicación de evidencias.
15. Liberación de recursos.

### Resultados de ejecución

| Indicador | Resultado |
|---|---:|
| Pruebas aprobadas en Colab | 262/262 |
| Pruebas aprobadas en GitHub Actions | 262/262 |
| Ejecución remota de referencia | #4 |
| Commit de referencia | 9988317 |
| Tiempo total | 109 segundos |
| Tiempo de despliegue Docker | 49 segundos |
| Pasos configurados aprobados | 15/15 |
| Servicios saludables | 2/2 |
| Identidad SHA-256 del modelo | f3112a5d11ad |

Consultar el historial de ejecuciones:

[GitHub Actions](https://github.com/jalfredolarrea-debug/Fase3-Industrializacion-IA-Crediticia/actions)

El despliegue se realizó temporalmente dentro del runner de GitHub Actions. Los recursos fueron liberados al finalizar la ejecución.

## 6. Monitoreo y auditoría

Se implementó un mecanismo de detección de cambios en la distribución de los datos mediante Population Stability Index (PSI).

| Variable | Normal | Degradado | Recuperado |
|---|---:|---:|---:|
| Monto | 0.000000 | 0.551357 | 0.000000 |
| Duración | 0.000000 | 0.715069 | 0.000000 |
| Edad | 0.000000 | 0.000000 | 0.000000 |

Se detectaron dos alertas críticas en escenarios controlados de simulación.

La auditoría operativa local obtuvo nueve controles aprobados de nueve evaluados.

El respaldo técnico preliminar permitió verificar la integridad de 108 archivos mediante SHA-256, sin incidencias.

## 7. Optimización computacional

| Indicador | Resultado |
|---|---:|
| Inferencia individual | 48.18 predicciones/s |
| Inferencia por lotes | 7,570.71 predicciones/s |
| Factor de mejora | 157.14 veces |
| Reducción relativa del tiempo | 99.36% |
| Diferencia máxima de probabilidades | 0.0 |

Los resultados corresponden a inferencia directa en CPU, con tres repeticiones de 200 registros.

La mejora computacional no implica una mejora predictiva ni acredita una reducción equivalente de costos en producción.

## 8. Gobernanza y gestión de riesgos

| Entorno | Dictamen |
|---|---|
| Experimental | GO condicionado |
| Productivo | NO-GO |

La automatización incorpora controles de autorización, integridad, versionado y revisión humana.

No se contempla la promoción automática a producción ni el reentrenamiento automático sin validación.

Antes de reconsiderar el dictamen productivo será necesario:

- Mejorar y validar la especificidad.
- Evaluar los costos de los errores de clasificación.
- Ampliar el análisis de equidad.
- Validar el modelo sobre datos independientes y representativos.
- Realizar pruebas de carga y disponibilidad.
- Evaluar las restricciones jurídicas y regulatorias aplicables.

## 9. Gestión de incidencias

Durante la implementación se identificaron y resolvieron incidencias relacionadas con:

- Compatibilidad entre MLflow y SQLAlchemy.
- Ubicación de archivos y configuración del repositorio.
- Disponibilidad de componentes de despliegue.

Los registros históricos de ejecuciones fallidas se conservan como evidencia de diagnóstico, corrección y recuperación.

La advertencia de obsolescencia de Node.js 20 constituye una acción pendiente de mantenimiento preventivo.

## 10. Reproducción del proyecto

Ejecutar desde la raíz del repositorio, en un entorno compatible con Python 3.13.

    pip install -r requirements-ci.txt

    python -m pytest -q --junitxml=evidence/fase3/ci_pytest.xml

    python deployment/ci_quality.py

    python src/register_model.py

    python deployment/reconcile.py --environment sandbox

    python monitoring/monitor.py

    python monitoring/benchmark.py

Para reproducir el despliegue experimental, con Docker instalado:

    docker compose up -d --build --wait

    python deployment/smoke_test.py

    docker compose down

Los tiempos de ejecución pueden variar según el entorno.

El notebook histórico conserva las evidencias originales. La variante corregida del notebook incorpora ajustes preventivos, aunque su reejecución integral permanece pendiente de validación.

## 11. Organización técnica

| Directorio | Contenido |
|---|---|
| src/ | Código fuente y registro de modelos |
| tests/ | Pruebas automatizadas |
| data/ | Datos históricos públicos |
| artifacts/ | Modelo y metadatos |
| frontend/ | Interfaz de usuario |
| deployment/ | Configuración declarativa y controles |
| monitoring/ | Monitoreo, benchmark y runbook |
| registry/ | Registro y manifiesto del modelo |
| evidence/ | Evidencias técnicas |
| notebooks/ | Notebooks del proyecto |
| .github/workflows/ | Pipeline CI/CD |


## 12. Entregables académicos

La Fase III comprende los siguientes entregables:

- Documento 1. Implementación del pipeline MLOps y GitOps.
- Documento 2. Monitoreo, auditoría y optimización.
- Portfolio técnico-estratégico.
- Notebook de Google Colab ejecutado.
- Repositorio de código fuente y configuraciones.
- Evidencias de pruebas automatizadas y despliegue mediante GitHub Actions.

### Presentación profesional y simulación de entrevista

El cuarto entregable se integra por dos videos complementarios:

1. Presentación ejecutiva del proyecto.
2. Simulación de entrevista profesional con preguntas técnicas, estratégicas y de gestión.

[Consultar ambos videos en Google Drive](https://drive.google.com/drive/folders/1moIh-UHlRB_MAdNXdDIH1ZC83OLhP_Ra?usp=sharing)

Los documentos académicos y materiales complementarios forman parte del paquete de entrega.


## 13. Conclusiones

El proyecto acredita la viabilidad técnica experimental de una solución de inteligencia artificial bajo mecanismos de automatización, trazabilidad, monitoreo y control.

La industrialización no debe confundirse con la autorización productiva. La aprobación de las pruebas técnicas y el despliegue satisfactorio no eliminan las limitaciones predictivas ni los riesgos asociados a las decisiones crediticias.

El principal resultado consiste en establecer una base tecnológica que permita evolucionar el modelo de manera ordenada, reproducible y auditable, manteniendo la supervisión humana y la separación entre las decisiones técnicas y las decisiones de riesgo.

Se mantiene el dictamen GO condicionado para el entorno experimental y NO-GO para el entorno productivo.

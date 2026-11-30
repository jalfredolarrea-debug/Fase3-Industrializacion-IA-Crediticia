# Runbook de operación y monitoreo

## Alcance

Sistema académico de evaluación de riesgo crediticio.
Uso exclusivamente experimental.

## Indicadores

- PSI inferior a 0.10: operación normal.
- PSI entre 0.10 y 0.25: alerta preventiva.
- PSI igual o superior a 0.25: incidente crítico.

Estos umbrales son criterios operativos propuestos
para el laboratorio, no límites regulatorios.

## Procedimiento

1. Detectar y registrar la desviación.
2. Identificar las variables afectadas.
3. Verificar la calidad y procedencia de los datos.
4. Escalar al responsable del modelo y gestión de riesgos.
5. Suspender cualquier promoción productiva.
6. Analizar la necesidad de recalibración o reentrenamiento.
7. Validar los resultados con datos independientes.
8. Documentar la recuperación y cerrar el incidente.

## Responsabilidades propuestas

- MLOps: monitoreo y diagnóstico técnico.
- Data Scientist: evaluación de datos y modelo.
- Riesgos: revisión de criterios de aceptación.
- Product Owner: impacto y priorización.
- Jurídico y Cumplimiento: evaluación de restricciones.

## Restricciones

El reentrenamiento no autoriza automáticamente
la promoción de un modelo.

El dictamen productivo permanece en NO-GO.
La recuperación de la simulación no constituye
evidencia de recuperación en producción real.

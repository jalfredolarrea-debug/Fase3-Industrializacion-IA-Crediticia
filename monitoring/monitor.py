
import json
import numpy as np
import pandas as pd

from pathlib import Path
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parents[1]
EVIDENCE = BASE / "evidence/fase3"

EVIDENCE.mkdir(parents=True, exist_ok=True)

datos = pd.read_csv(BASE / "data/creditos.csv")

config = json.loads(
    (BASE / "monitoring/alert_config.json").read_text()
)

def calcular_psi(referencia, actual):

    cortes = np.unique(
        np.quantile(
            referencia,
            np.linspace(0, 1, 11)
        )
    )

    cortes = np.concatenate([
        [-np.inf],
        cortes[1:-1],
        [np.inf]
    ])

    esperado = np.histogram(
        referencia, bins=cortes
    )[0].astype(float)

    observado = np.histogram(
        actual, bins=cortes
    )[0].astype(float)

    esperado /= esperado.sum()
    observado /= observado.sum()

    esperado = np.maximum(esperado, 0.000001)
    observado = np.maximum(observado, 0.000001)

    esperado /= esperado.sum()
    observado /= observado.sum()

    return float(np.sum(
        (observado - esperado)
        * np.log(observado / esperado)
    ))

referencia = datos.copy()

# Escenarios controlados y reproducibles.
# No representan clientes reales en produccion.

normal = referencia.copy()

degradado = referencia.copy()

degradado["amount"] = np.minimum(
    degradado["amount"] * 1.8,
    referencia["amount"].max()
).round().astype(int)

degradado["duration"] = np.minimum(
    degradado["duration"] * 1.5,
    referencia["duration"].max()
).round().astype(int)

recuperado = referencia.copy()

escenarios = {
    "NORMAL": normal,
    "DEGRADADO": degradado,
    "RECUPERADO": recuperado
}

registros = []

for escenario, muestra in escenarios.items():

    for variable in config["variables"]:

        psi = calcular_psi(
            referencia[variable],
            muestra[variable]
        )

        if psi >= config["psi_critico"]:
            estado = "CRITICO"

        elif psi >= config["psi_alerta"]:
            estado = "ALERTA"

        else:
            estado = "NORMAL"

        registros.append({
            "fecha_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            "escenario": escenario,
            "variable": variable,
            "psi": round(psi, 6),
            "estado": estado,
            "accion": (
                config["accion"]
                if estado != "NORMAL"
                else "CONTINUAR MONITOREO"
            )
        })

resultados = pd.DataFrame(registros)

resultados.to_csv(
    EVIDENCE / "12_monitoreo_drift.csv",
    index=False
)

normal_ok = (
    resultados.loc[
        resultados["escenario"] == "NORMAL",
        "estado"
    ] == "NORMAL"
).all()

deteccion_ok = (
    resultados.loc[
        resultados["escenario"] == "DEGRADADO",
        "estado"
    ] != "NORMAL"
).any()

recuperacion_ok = (
    resultados.loc[
        resultados["escenario"] == "RECUPERADO",
        "estado"
    ] == "NORMAL"
).all()

resumen = {
    "tipo": "Simulacion controlada",
    "metrica": "Population Stability Index",
    "variables_monitoreadas": len(config["variables"]),
    "escenarios": len(escenarios),
    "operacion_normal_verificada": bool(normal_ok),
    "degradacion_detectada": bool(deteccion_ok),
    "recuperacion_simulada_verificada": bool(
        recuperacion_ok
    ),
    "alertas_criticas": int(
        (resultados["estado"] == "CRITICO").sum()
    ),
    "dictamen_productivo": "NO-GO"
}

(EVIDENCE / "13_resumen_monitoreo.json").write_text(
    json.dumps(resumen, indent=4)
)

print(
    resultados[
        ["escenario", "variable", "psi", "estado"]
    ].to_string(index=False)
)

print("\nRESUMEN DEL MONITOREO")
print(json.dumps(resumen, indent=4))

assert normal_ok
assert deteccion_ok
assert recuperacion_ok

print("\nMONITOREO: PASS")

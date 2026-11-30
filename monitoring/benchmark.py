
import json
import time
import joblib
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
EVIDENCE = BASE / "evidence/fase3"

modelo = joblib.load(
    BASE / "artifacts/modelo_riesgo.joblib"
)

metadata = json.loads(
    (BASE / "artifacts/metadata.json").read_text()
)

datos = pd.read_csv(BASE / "data/creditos.csv")

X = datos[metadata["variables"]].sample(
    n=200,
    random_state=42
).reset_index(drop=True)

REPETICIONES = 3

# Calentamiento

modelo.predict_proba(X.iloc[:10])

resultados = []

for repeticion in range(REPETICIONES):

    inicio = time.perf_counter()

    individual = np.vstack([
        modelo.predict_proba(X.iloc[[i]])[0]
        for i in range(len(X))
    ])

    tiempo_individual = time.perf_counter() - inicio

    inicio = time.perf_counter()

    batch = modelo.predict_proba(X)

    tiempo_batch = time.perf_counter() - inicio

    diferencia = float(
        np.max(np.abs(individual - batch))
    )

    assert np.allclose(
        individual,
        batch,
        atol=1e-10,
        rtol=0
    )

    resultados.append({
        "repeticion": repeticion + 1,
        "registros": len(X),
        "segundos_individual": tiempo_individual,
        "segundos_batch": tiempo_batch,
        "throughput_individual": (
            len(X) / tiempo_individual
        ),
        "throughput_batch": (
            len(X) / tiempo_batch
        ),
        "factor_mejora": (
            tiempo_individual / tiempo_batch
        ),
        "diferencia_maxima": diferencia
    })

df = pd.DataFrame(resultados)

df.to_csv(
    EVIDENCE / "15_benchmark_optimizacion.csv",
    index=False
)

individual_mediana = float(
    df["throughput_individual"].median()
)

batch_mediana = float(
    df["throughput_batch"].median()
)

resumen = {
    "registros_por_repeticion": len(X),
    "repeticiones": REPETICIONES,
    "throughput_individual": individual_mediana,
    "throughput_batch": batch_mediana,
    "factor_mejora": (
        batch_mediana / individual_mediana
    ),
    "reduccion_tiempo_porcentual": (
        100 * (
            1 - individual_mediana / batch_mediana
        )
    ),
    "diferencia_maxima_probabilidades": float(
        df["diferencia_maxima"].max()
    ),
    "equivalencia_predictiva": True,
    "alcance": "Inferencia directa del modelo en CPU"
}

(EVIDENCE / "16_resumen_optimizacion.json").write_text(
    json.dumps(resumen, indent=4)
)

fig, ax = plt.subplots(figsize=(8, 4.5))

valores = [
    individual_mediana,
    batch_mediana
]

barras = ax.bar(
    ["Inferencia individual", "Inferencia batch"],
    valores,
    color=["#64748b", "#007f86"]
)

ax.bar_label(
    barras,
    fmt="%.1f",
    padding=5
)

ax.set_ylim(0, max(valores) * 1.18)

ax.set_ylabel("Predicciones por segundo")
ax.set_title("Optimización del desempeño de inferencia")

ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()

fig.savefig(
    EVIDENCE / "17_optimizacion_throughput.png",
    dpi=180,
    bbox_inches="tight"
)

plt.close(fig)

print(df.round(6).to_string(index=False))

print("\nRESUMEN DE OPTIMIZACION")
print(json.dumps(resumen, indent=4))

print("\nEQUIVALENCIA PREDICTIVA: PASS")

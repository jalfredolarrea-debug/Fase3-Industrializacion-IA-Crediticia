
import json
import hashlib
import os
import mlflow

from pathlib import Path
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parents[1]

EVIDENCE = BASE / "evidence/fase3"
REGISTRY = BASE / "registry"

EVIDENCE.mkdir(parents=True, exist_ok=True)
REGISTRY.mkdir(parents=True, exist_ok=True)

historico = json.loads(
    (
        BASE /
        "evidence/actividad9/30_resumen_final.json"
    ).read_text()
)

modelo = BASE / "artifacts/modelo_riesgo.joblib"

archivos = [
    "artifacts/modelo_riesgo.joblib",
    "artifacts/metadata.json",
    "data/creditos.csv",
    "src/api.py",
    "src/train_model.py",
    "evidence/predicciones.csv",
    "evidence/particiones.csv",
    "requirements-ci.txt"
]

manifest = {
    archivo: hashlib.sha256(
        (BASE / archivo).read_bytes()
    ).hexdigest()
    for archivo in archivos
}

version = manifest[
    "artifacts/modelo_riesgo.joblib"
][:12]

db = REGISTRY / "mlflow.db"

mlflow.set_tracking_uri(
    f"sqlite:///{db}"
)

experimento = mlflow.get_experiment_by_name(
    "Fase3_Riesgo_Crediticio"
)

if experimento is None:
    mlflow.create_experiment(
        "Fase3_Riesgo_Crediticio",
        artifact_location=(
            REGISTRY / "artifacts"
        ).as_uri()
    )

mlflow.set_experiment(
    "Fase3_Riesgo_Crediticio"
)

with mlflow.start_run(
    run_name=f"modelo-{version}"
) as run:

    mlflow.log_params({
        "algoritmo": historico["modelo"],
        "umbral": historico["umbral"],
        "version_sha256": version,
        "origen": "Actividad 9",
        "entorno": "experimental"
    })

    mlflow.log_metrics({
        "sensibilidad": historico["sensibilidad"],
        "especificidad": historico["especificidad"],
        "roc_auc": historico["roc_auc"]
    })

    mlflow.set_tags({
        "dictamen_productivo": "NO-GO",
        "dictamen_experimental": "GO condicionado",
        "tipo_metricas": "historicas",
        "git_commit": os.environ.get(
            "GITHUB_SHA", "ejecucion-local"
        )
    })

    mlflow.log_artifact(
        str(modelo),
        artifact_path="modelo"
    )

    mlflow.log_artifact(
        str(BASE / "artifacts/metadata.json"),
        artifact_path="modelo"
    )

    run_id = run.info.run_id

nombre_modelo = "Riesgo_Crediticio"

cliente = mlflow.tracking.MlflowClient()

version_registrada = mlflow.register_model(
    f"runs:/{run_id}/modelo",
    nombre_modelo
)

cliente.set_model_version_tag(
    nombre_modelo,
    version_registrada.version,
    "sha256",
    manifest["artifacts/modelo_riesgo.joblib"]
)

cliente.set_model_version_tag(
    nombre_modelo,
    version_registrada.version,
    "dictamen_productivo",
    "NO-GO"
)

registro = {
    "fecha_utc": datetime.now(
        timezone.utc
    ).isoformat(),
    "modelo": nombre_modelo,
    "version_mlflow": version_registrada.version,
    "version_sha256": version,
    "run_id": run_id,
    "dictamen_productivo": "NO-GO",
    "dictamen_experimental": "GO condicionado",
    "metricas": {
        "sensibilidad": historico["sensibilidad"],
        "especificidad": historico["especificidad"],
        "roc_auc": historico["roc_auc"]
    },
    "manifest_sha256": manifest
}

(REGISTRY / "manifest.json").write_text(
    json.dumps(registro, indent=4)
)

(EVIDENCE / "07_registro_modelo.json").write_text(
    json.dumps(registro, indent=4)
)

print("\n" + "=" * 60)
print("REGISTRO Y VERSIONADO COMPLETADO")
print("=" * 60)

for clave in [
    "modelo",
    "version_mlflow",
    "version_sha256",
    "run_id",
    "dictamen_productivo"
]:
    print(clave, ":", registro[clave])

print("Artefactos versionados:", len(manifest))

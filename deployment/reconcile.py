
import json
import hashlib
import argparse

from pathlib import Path
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parents[1]

parser = argparse.ArgumentParser()

parser.add_argument(
    "--environment",
    choices=["sandbox", "production"],
    default="sandbox"
)

args = parser.parse_args()

EVIDENCE = BASE / "evidence/fase3"

config = json.loads(
    (
        BASE /
        "deployment/desired_state.json"
    ).read_text()
)

registro = json.loads(
    (BASE / "registry/manifest.json").read_text()
)

pruebas = json.loads(
    (
        EVIDENCE /
        "06_resumen_pruebas.json"
    ).read_text()
)

modelo = BASE / config["modelo"]["ruta"]

hash_real = hashlib.sha256(
    modelo.read_bytes()
).hexdigest()

controles = {
    "integridad_modelo": (
        hash_real == config["modelo"]["sha256"]
    ),
    "version_correcta": (
        registro["version_sha256"]
        == config["modelo"]["version_sha256"]
    ),
    "integridad_artefactos": all(
        hashlib.sha256(
            (BASE / ruta).read_bytes()
        ).hexdigest() == sha256
        for ruta, sha256 in
        registro["manifest_sha256"].items()
    ),
    "pruebas_aprobadas": (
        pruebas["estado"] == "PASS"
        and pruebas["porcentaje_aprobacion"] == 100
        and pruebas["pruebas_totales"]
        >= config["calidad"]["pruebas_minimas"]
    ),
    "entorno_autorizado": (
        config["gobernanza"]["permitir_sandbox"]
        if args.environment == "sandbox"
        else (
            config["gobernanza"]["permitir_produccion"]
            and config["gobernanza"][
                "dictamen_productivo"
            ] == "GO"
        )
    )
}

autorizado = all(controles.values())

resultado = {
    "fecha_utc": datetime.now(
        timezone.utc
    ).isoformat(),
    "entorno": args.environment,
    "version": registro["version_sha256"],
    "controles": controles,
    "autorizado": autorizado,
    "estado": (
        "AUTORIZADO" if autorizado else "BLOQUEADO"
    )
}

ruta = EVIDENCE / (
    f"09_gate_{args.environment}.json"
)

ruta.write_text(
    json.dumps(resultado, indent=4)
)

print(json.dumps(resultado, indent=4))

raise SystemExit(0 if autorizado else 1)

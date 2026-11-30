
import json
import subprocess
import urllib.request

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

EVIDENCE = BASE / "evidence/fase3"

config = json.loads(
    subprocess.check_output(
        ["docker", "compose", "config", "--format", "json"],
        cwd=BASE,
        text=True
    )
)

servicios = config["services"]

resultados = []

for nombre, servicio in servicios.items():

    for puerto in servicio.get("ports", []):

        publicado = puerto.get("published")

        if not publicado:
            continue

        for endpoint in ["/health", "/"]:

            url = (
                f"http://127.0.0.1:"
                f"{publicado}{endpoint}"
            )

            try:
                with urllib.request.urlopen(
                    url, timeout=15
                ) as respuesta:

                    resultados.append({
                        "servicio": nombre,
                        "url": url,
                        "status": respuesta.status,
                        "respuesta": respuesta.read(
                            500
                        ).decode(
                            "utf-8",
                            errors="replace"
                        )
                    })

            except Exception as error:

                resultados.append({
                    "servicio": nombre,
                    "url": url,
                    "error": str(error)
                })

(
    EVIDENCE / "ci_smoke_test.json"
).write_text(
    json.dumps(resultados, indent=4)
)

print(json.dumps(resultados, indent=4))

assert any(
    r.get("status") == 200
    and r["url"].endswith("/health")
    for r in resultados
), "No se verifico el healthcheck de la API"

assert all(
    any(
        r["servicio"] == nombre
        and r.get("status") == 200
        for r in resultados
    )
    for nombre, servicio in servicios.items()
    if servicio.get("ports")
), "Existe un servicio publicado sin respuesta HTTP 200"

print("SMOKE TEST: PASS")


import json
import xml.etree.ElementTree as ET

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

EVIDENCE = BASE / "evidence/fase3"

raiz = ET.parse(
    EVIDENCE / "ci_pytest.xml"
).getroot()

suites = (
    [raiz]
    if raiz.tag == "testsuite"
    else list(raiz.findall("testsuite"))
)

totales = {
    k: sum(
        int(s.attrib.get(k, 0))
        for s in suites
    )
    for k in [
        "tests", "failures", "errors", "skipped"
    ]
}

assert totales["tests"] >= 262

assert (
    totales["failures"]
    + totales["errors"]
    + totales["skipped"]
) == 0

resumen = {
    "entorno": "GitHub Actions",
    "pruebas_totales": totales["tests"],
    "pruebas_aprobadas": totales["tests"],
    "porcentaje_aprobacion": 100,
    "estado": "PASS"
}

(
    EVIDENCE / "06_resumen_pruebas.json"
).write_text(
    json.dumps(resumen, indent=4)
)

print(json.dumps(resumen, indent=4))

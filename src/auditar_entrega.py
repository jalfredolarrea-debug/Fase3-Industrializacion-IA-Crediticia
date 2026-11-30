
import json
import hashlib
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

manifest = json.loads(
    (
        BASE /
        "evidence/fase3/manifest_entrega.json"
    ).read_text()
)

errores = []

for ruta, huella in manifest.items():

    archivo = BASE / ruta

    if not archivo.is_file():
        errores.append(f"FALTANTE: {ruta}")
        continue

    actual = hashlib.sha256(
        archivo.read_bytes()
    ).hexdigest()

    if actual != huella:
        errores.append(f"MODIFICADO: {ruta}")

print("Archivos auditados:", len(manifest))
print("Incidencias:", len(errores))

for error in errores:
    print(error)

assert len(manifest) > 0
assert not errores, "Integridad no verificada"

print("AUDITORIA DE INTEGRIDAD: PASS")

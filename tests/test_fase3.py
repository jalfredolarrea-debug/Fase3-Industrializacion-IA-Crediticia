
import json
import math
from pathlib import Path

import pandas as pd
import pytest
from fastapi.testclient import TestClient

from src.api import app, MODELO, METADATA, CAMPOS

BASE = Path(__file__).resolve().parents[1]

CLIENTE = TestClient(app)

DATOS = pd.read_csv(BASE / "data/creditos.csv")

REFERENCIAS = pd.read_csv(
    BASE / "evidence/predicciones.csv"
)

VARIABLES = METADATA["variables"]

UMBRAL = METADATA["umbral"]


def entrada(indice=0):
    return {
        v: int(DATOS.iloc[indice][v])
        for v in VARIABLES
    }


def predecir(datos):
    respuesta = CLIENTE.post("/predict", json=datos)

    assert respuesta.status_code == 200

    resultado = respuesta.json()

    p = resultado["probabilidad_riesgo_alto"]

    assert math.isfinite(p)
    assert 0 <= p <= 1

    assert resultado["umbral"] == UMBRAL

    assert resultado["clasificacion"] in [
        "RIESGO ALTO",
        "RIESGO NO ALTO"
    ]

    if abs(p - UMBRAL) > 0.000001:
        assert (
            resultado["clasificacion"] == "RIESGO ALTO"
        ) == (p >= UMBRAL)

    return resultado


# ------------------------------------------------------------
# GRUPO 1. CALIDAD DE DATOS
# ------------------------------------------------------------

def test_dimensiones_dataset():
    assert len(DATOS) == 1000
    assert len(VARIABLES) == 20


def test_variables_requeridas():
    assert set(VARIABLES).issubset(DATOS.columns)


def test_ausencia_nulos():
    assert not DATOS[VARIABLES].isna().any().any()


def test_dominios_dataset():
    for campo in CAMPOS:
        valores = DATOS[campo["nombre"]]

        if campo["tipo"] == "categorica":
            assert valores.isin(campo["opciones"]).all()
        else:
            assert valores.between(
                campo["minimo"],
                campo["maximo"]
            ).all()


def test_datos_enteros():
    for variable in VARIABLES:
        assert (DATOS[variable] % 1 == 0).all()


# ------------------------------------------------------------
# GRUPO 2. INTEGRIDAD DEL MODELO
# ------------------------------------------------------------

def test_modelo_disponible():
    assert hasattr(MODELO, "predict_proba")


def test_umbral_historico():
    assert UMBRAL == pytest.approx(0.28)


def test_clases_modelo():
    assert list(MODELO.classes_) == [0, 1]


def test_dictamen_no_go():
    assert "NO-GO" in METADATA["dictamen"]


# ------------------------------------------------------------
# GRUPO 3. FUNCIONAMIENTO DE LA API
# ------------------------------------------------------------

def test_health():
    respuesta = CLIENTE.get("/health")

    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "operativo"


def test_schema():
    respuesta = CLIENTE.get("/schema")

    assert respuesta.status_code == 200
    assert respuesta.json()["variables"] == VARIABLES


def test_prediccion_valida():
    resultado = predecir(entrada())

    assert "NO-GO" in resultado["dictamen"]


def test_prediccion_determinista():
    caso = entrada()

    assert predecir(caso) == predecir(caso)


# ------------------------------------------------------------
# GRUPO 4. VALIDACION DE ENTRADAS INVALIDAS
# ------------------------------------------------------------

@pytest.mark.parametrize(
    "tipo",
    [
        "faltante",
        "adicional",
        "negativo",
        "texto",
        "categoria_invalida",
        "decimal"
    ]
)
def test_entrada_invalida(tipo):

    caso = entrada()

    if tipo == "faltante":
        caso.pop("age")

    elif tipo == "adicional":
        caso["campo_inexistente"] = 1

    elif tipo == "negativo":
        caso["amount"] = -1

    elif tipo == "texto":
        caso["amount"] = "texto_invalido"

    elif tipo == "categoria_invalida":
        caso["status"] = 99999

    elif tipo == "decimal":
        caso["amount"] = 100.5

    respuesta = CLIENTE.post("/predict", json=caso)

    assert respuesta.status_code == 422


# ------------------------------------------------------------
# GRUPO 5. REGRESION HISTORICA
# ------------------------------------------------------------

def test_referencias_historicas():
    assert len(REFERENCIAS) == 200

    assert REFERENCIAS[
        "indice_original"
    ].is_unique


@pytest.mark.parametrize(
    "referencia",
    REFERENCIAS.to_dict("records")
)
def test_regresion_historica(referencia):

    indice = int(referencia["indice_original"])

    resultado = predecir(entrada(indice))

    probabilidad = float(
        referencia["probabilidad_forest"]
    )

    observada = resultado[
        "probabilidad_riesgo_alto"
    ]

    assert abs(
        observada - probabilidad
    ) <= 0.0000006

    clasificacion = int(
        resultado["clasificacion"] == "RIESGO ALTO"
    )

    assert clasificacion == int(
        referencia["prediccion_forest"]
    )


# ------------------------------------------------------------
# GRUPO 6. COMPORTAMIENTO EN VALORES EXTREMOS
# ------------------------------------------------------------

@pytest.mark.parametrize("campo", CAMPOS)
@pytest.mark.parametrize("extremo", ["minimo", "maximo"])
def test_variacion_individual(campo, extremo):

    caso = entrada()

    nombre = campo["nombre"]

    if campo["tipo"] == "categorica":
        opciones = campo["opciones"]

        valor = (
            min(opciones)
            if extremo == "minimo"
            else max(opciones)
        )

    else:
        valor = campo[extremo]

    caso[nombre] = int(valor)

    resultado = predecir(caso)

    assert resultado == predecir(caso)


@pytest.mark.parametrize("extremo", ["minimo", "maximo"])
def test_perfiles_extremos(extremo):

    caso = {}

    for campo in CAMPOS:

        if campo["tipo"] == "categorica":
            opciones = campo["opciones"]

            valor = (
                min(opciones)
                if extremo == "minimo"
                else max(opciones)
            )

        else:
            valor = campo[extremo]

        caso[campo["nombre"]] = int(valor)

    predecir(caso)

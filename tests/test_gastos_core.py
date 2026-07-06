from pathlib import Path
import sys
import os

# Añadir la carpeta raíz (D:\Python) al sys.path para que encuentre gastos_core.py
ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from gastos_core import (
    cargar_gastos,
    guardar_gastos,
    agregar_gasto,
    resumen_por_categoria,
    resumen_general,
)

def test_agregar_gasto_y_resumen_basico():
    gastos = []
    gastos = agregar_gasto(gastos, "2026-06-24", "comida", "almuerzo", 10.0)
    gastos = agregar_gasto(gastos, "2026-06-24", "transporte", "bus", 5.0)

    assert len(gastos) == 2

    rg = resumen_general(gastos)
    assert rg["n_gastos"] == 2
    assert rg["total"] == 15.0
    assert rg["promedio"] == 7.5

    rc = resumen_por_categoria(gastos)
    assert rc["comida"] == 10.0
    assert rc["transporte"] == 5.0


def test_cargar_y_guardar_gastos_tmp(tmp_path: Path):
    path = tmp_path / "gastos.json"
    datos = [
        {"fecha": "2026-06-24", "categoria": "comida", "descripcion": "almuerzo", "monto": 12.5},
        {"fecha": "2026-06-24", "categoria": "transporte", "descripcion": "bus", "monto": 2.8},
    ]
    guardar_gastos(datos, str(path))
    cargados = cargar_gastos(str(path))
    assert cargados == datos


def test_cargar_gastos_archivo_inexistente(tmp_path: Path):
    path = tmp_path / "no_existe.json"
    gastos = cargar_gastos(str(path))
    assert gastos == []
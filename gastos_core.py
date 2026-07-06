from __future__ import annotations
from typing import List, Dict, Any
import json
import os
from datetime import date

Gasto = Dict[str, Any]


def cargar_gastos(path: str) -> List[Gasto]:
    """Carga lista de gastos desde un JSON. Si no existe, devuelve lista vacía."""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            # archivo corrupto o vacío
            return []
    if not isinstance(data, list):
        return []
    return data


def guardar_gastos(gastos: List[Gasto], path: str) -> None:
    """Guarda la lista de gastos en un JSON."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(gastos, f, ensure_ascii=False, indent=2)


def agregar_gasto(gastos: List[Gasto],
                  fecha: str,
                  categoria: str,
                  descripcion: str,
                  monto: float) -> List[Gasto]:
    """Añade un gasto a la lista y devuelve la nueva lista."""
    gasto = {
        "fecha": fecha,
        "categoria": categoria,
        "descripcion": descripcion,
        "monto": float(monto),
    }
    return gastos + [gasto]


def resumen_por_categoria(gastos: List[Gasto]) -> Dict[str, float]:
    res: Dict[str, float] = {}
    for g in gastos:
        cat = g.get("categoria", "sin_categoria")
        monto = float(g.get("monto", 0.0))
        res[cat] = res.get(cat, 0.0) + monto
    return res


def resumen_general(gastos: List[Gasto]) -> Dict[str, Any]:
    n = len(gastos)
    total = sum(float(g.get("monto", 0.0)) for g in gastos)
    promedio = total / n if n else 0.0
    return {
        "n_gastos": n,
        "total": total,
        "promedio": promedio,
    }

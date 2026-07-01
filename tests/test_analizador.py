import json
import pytest
from analizador import parsear_floats, calcular_estadisticas, leer_csv, guardar_resumen

def test_parsear_floats_ignora_invalidos():
    lines = ["23.5", "19,2", "bad", "27"]
    vals, invalidas = parsear_floats(lines)
    assert vals == [23.5, 19.2, 27.0]
    assert invalidas == 1

def test_calcular_estadisticas_con_datos():
    vals = [10.0, 20.0, 30.0]
    stats = calcular_estadisticas(vals)
    assert stats["count"] == 3
    assert stats["min"] == 10.0
    assert stats["max"] == 30.0
    assert pytest.approx(stats["mean"], rel=1e-9) == 20.0
    assert stats["median"] == 20.0
    assert stats["above_mean"] == 1

def test_calcular_estadisticas_vacio():
    stats = calcular_estadisticas([])
    assert stats["count"] == 0
    assert stats["min"] is None
    assert stats["mean"] is None

def test_leer_csv_tmpfile(tmp_path):
    p = tmp_path / "t.csv"
    p.write_text("temp\n1.5\n2,5\nbad\n")
    lines = leer_csv(str(p))
    assert lines == ["1.5", "2,5", "bad"]

def test_guardar_resumen_tmp(tmp_path):
    stats = {"count": 2, "min": 1.0, "max": 3.0, "mean": 2.0, "median": 2.0, "above_mean": 1}
    out = tmp_path / "res.json"
    guardar_resumen(stats, invalidas=1, path=str(out))
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["invalidas"] == 1
    assert data["count"] == 2


    import logging
logging.basicConfig(
    filename="analizador.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


from os import name
from typing import Dict, Any, List, Tuple
import argparse
import json

def parsear_floats(lineas: List[str]) -> Tuple[List[float], int]:
    valores: List[float] = []
    invalidas = 0
    for s in lineas:
        try:
            v = float(s.replace(",", "."))
            valores.append(v)
        except ValueError:
            invalidas += 1
            logging.debug("Línea inválida ignorada: %s", s)
    return valores, invalidas

def calcular_estadisticas(vals: List[float]) -> Dict[str, Any]:
    res: Dict[str, Any] = {}
    n = len(vals)
    res["count"] = n
    if n == 0:
        res.update({"min": None, "max": None, "mean": None, "median": None, "above_mean": 0})
        return res
    vals_sorted = sorted(vals)
    minimo = vals_sorted[0]
    maximo = vals_sorted[-1]
    mean = sum(vals) / n
    if n % 2 == 1:
        median = vals_sorted[n // 2]
    else:
        median = (vals_sorted[n // 2 - 1] + vals_sorted[n // 2]) / 2
    above = sum(1 for x in vals if x > mean)
    res.update({"min": minimo, "max": maximo, "mean": mean, "median": median, "above_mean": above})
    return res

def imprimir_resultados(stats: dict, invalidas: int) -> None:
    n = stats.get("count", 0)
    print(f"Lecturas válidas: {n}")
    if invalidas:
        print(f"Líneas inválidas ignoradas: {invalidas}")
    if n == 0:
        print("No hay lecturas válidas para mostrar estadísticas.")
        return
    print(f"Temperatura mínima: {stats['min']:.2f}")
    print(f"Temperatura máxima: {stats['max']:.2f}")
    print(f"Promedio: {stats['mean']:.2f}")
    print(f"Mediana: {stats['median']:.2f}")
    print(f"Lecturas por encima de la media: {stats['above_mean']}")


def leer_csv(ruta: str) -> List[str]:
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            lines = [ln.strip() for ln in f if ln.strip()]
    except FileNotFoundError:
        logging.error("Archivo no encontrado: %s", ruta)
        raise
    except PermissionError:
        logging.error("Permiso denegado al abrir: %s", ruta)
        raise
    except Exception as e:
        logging.exception("Error inesperado leyendo %s: %s", ruta, e)
        raise
    # omitir header
    if lines and lines[0].lower().startswith("temp"):
        return lines[1:]
    return lines

def guardar_resumen(stats: Dict[str, Any], invalidas: int, path: str = "resumen.json") -> None:
    resumen = {"invalidas": invalidas, **stats}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(resumen, f, ensure_ascii=False, indent=2)

def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Analizador de temperaturas desde CSV")
    p.add_argument("-a", "--archivo", default="temperaturas.csv",
                   help="Ruta al archivo CSV (por defecto: temperaturas.csv)")
    p.add_argument("--guardar", action="store_true",
                   help="Guardar resumen en 'resumen.json' en la carpeta actual")
    return p.parse_args()

if name == "main":
    args = parse_args()
    path = args.archivo
    try:
        lineas = leer_csv(path)
    except FileNotFoundError:
        print(f"Error: archivo no encontrado: {path}")
        logging.warning("Usuario intentó archivo inexistente: %s", path)
    except PermissionError:
        print(f"Error: permiso denegado al abrir: {path}")
    except Exception:
        print("Ocurrió un error al leer el archivo. Revisa analizador.log")
    else:
        vals, invalidas = parsear_floats(lineas)
        stats = calcular_estadisticas(vals)
        imprimir_resultados(stats, invalidas)
        if args.guardar:
            try:
                guardar_resumen(stats, invalidas, path="resumen.json")
            except Exception as e:
                logging.exception("No se pudo guardar resumen: %s", e)
                print("Error al guardar resumen. Revisa analizador.log")
            else:
                print("Resumen guardado en 'resumen.json'")
    finally:
        logging.info("Ejecución finalizada para archivo: %s", path)


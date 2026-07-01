from typing import Dict, Any, List, Tuple
import argparse
import json
import logging
import os

logging.basicConfig(
    filename="analizador.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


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

    res.update({
        "min": minimo,
        "max": maximo,
        "mean": mean,
        "median": median,
        "above_mean": above
    })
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

    # Omitir header si la primera línea empieza por "temp"
    if lines and lines[0].lower().startswith("temp"):
        return lines[1:]
    return lines


def guardar_resumen(stats: Dict[str, Any], invalidas: int, path: str = "resumen.json") -> None:
    resumen = {"invalidas": invalidas, **stats}
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(resumen, f, ensure_ascii=False, indent=2)
    except Exception:
        logging.exception("No se pudo guardar resumen en %s", path)
        raise


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Analizador de temperaturas desde CSV")
    p.add_argument("-a", "--archivo", default="temperaturas.csv",
                   help="Ruta al archivo CSV (por defecto: temperaturas.csv)")
    p.add_argument("--guardar", action="store_true",
                   help="Guardar resumen en 'resumen.json' en la carpeta actual")
    return p.parse_args()


if __name__ == "__main__":
    args = parse_args()
    path = args.archivo
    logging.info("Inicio de ejecución para: %s", path)

    if not os.path.exists(path):
        print(f"Error: ruta no encontrada: {path}")
        logging.warning("Ruta no encontrada: %s", path)
    elif os.path.isdir(path):
        print(f"Error: la ruta es un directorio, debe indicar un archivo CSV: {path}")
        logging.warning("Se proporcionó un directorio en lugar de archivo: %s", path)
    else:
        try:
            lineas = leer_csv(path)
        except FileNotFoundError:
            print(f"Error: archivo no encontrado: {path}")
        except PermissionError:
            print(f"Error: permiso denegado al abrir: {path}")
        except Exception:
            print("Ocurrió un error al leer el archivo. Revisa analizador.log")
            logging.exception("Error no esperado en main para: %s", path)
        else:
            vals, invalidas = parsear_floats(lineas)
            stats = calcular_estadisticas(vals)
            imprimir_resultados(stats, invalidas)
            if args.guardar:
                try:
                    guardar_resumen(stats, invalidas, path="resumen.json")
                except Exception:
                    print("Error al guardar resumen. Revisa analizador.log")
                else:
                    print("Resumen guardado en 'resumen.json'")
    logging.info("Ejecución finalizada para archivo: %s", path)





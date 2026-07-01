
from typing import List

def leer_csv(path: str) -> List[str]:
    """Lee un CSV simple y devuelve las líneas (excluye header si existe)."""
    lineas: List[str] = []
    with open(path, "r", encoding="utf-8") as f:
        for i, linea in enumerate(f):
            linea = linea.strip()
            if i == 0 and linea.lower().startswith("temp"):
                continue
            if linea:
                lineas.append(linea)
    return lineas


if __name__ == "__main__":
    lineas = leer_csv("temperaturas.csv")
    print("líneas leídas:", lineas)
    print("valores parseados:", parsear_floats(lineas))
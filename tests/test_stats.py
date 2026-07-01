from typing import List, Optional

def mi_min(lista: List[float]) -> float:
    if not lista:
        raise ValueError("la lista está vacía")
    menor = lista[0]
    for x in lista[1:]:
        if x < menor:
            menor = x
    return menor

def mi_max(lista: List[float]) -> float:
    if not lista:
        raise ValueError("la lista está vacía")
    mayor = lista[0]
    for x in lista[1:]:
        if x > mayor:
            mayor = x
    return mayor

def obtener_promedio(lista: List[float]) -> Optional[float]:
    if not lista:
        return None
    return sum(lista) / len(lista)

def calcular_mediana(lista: List[float]) -> Optional[float]:
    if not lista:
        return None
    datos = sorted(lista)
    n = len(datos)
    if n % 2 == 0:
        return (datos[n // 2 - 1] + datos[n // 2]) / 2
    return datos[n // 2]

def desviacion_estandar(lista: List[float], muestra: bool = False) -> Optional[float]:
    if not lista:
        return None
    n = len(lista)
    if muestra and n < 2:
        return None
    media = sum(lista) / n
    suma_cuadrados = sum((x - media) ** 2 for x in lista)
    varianza = suma_cuadrados / (n - 1) if muestra else suma_cuadrados / n
    return varianza ** 0.5

def pedir_numeros(ignore_duplicates: bool = False) -> List[float]:
    numeros: List[float] = []
    vistos = set()
    while True:
        entrada = input('Ingresa un número (o "salir" para terminar): ').strip()
        if entrada.lower() in ("salir", "s"):
            break
        try:
            n = float(entrada.replace(",", "."))
            if ignore_duplicates:
                key = round(n, 8)
                if key in vistos:
                    print("Número duplicado ignorado.")
                    continue
                vistos.add(key)
            numeros.append(n)
        except ValueError:
            print("Entrada inválida. Ingresa un número válido o 'salir'.")
    return numeros

def main():
    resp = input("¿Ignorar duplicados? (s/n): ").strip().lower()
    ignore = (resp == "s")
    nums = pedir_numeros(ignore_duplicates=ignore)
    if not nums:
        print("No se ingresaron números.")
        return

    mayor = mi_max(nums)
    menor = mi_min(nums)
    promedio = obtener_promedio(nums)
    mediana = calcular_mediana(nums)
    desv = desviacion_estandar(nums, muestra=False)  # cambiar a True si quieres desviación muestral

    print(f"Mayor: {mayor}")
    print(f"Menor: {menor}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Mediana: {mediana:.2f}")
    print(f"Desviación estándar: {desv:.2f}")

if __name__ == "__main__":
    main()

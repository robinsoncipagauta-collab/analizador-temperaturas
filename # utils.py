# utils.py

#def mi_max(lista):
    #"""Devuelve el mayor elemento de la lista.
    #Lanza ValueError si la lista está vacía.
    #Soporta ints y floats.
    #"""
    #if not lista:
     #   raise ValueError("la lista está vacía")
    #mayor = lista[0]
    #for x in lista[1:]:
       # if x > mayor:
        #    mayor = x
    #return mayor
    

def mi_min(lista):
    """Devuelve el menor elemento de la lista.
    Lanza ValueError si la lista está vacía.
    Soporta ints y floats.
    """
    if not lista:
        raise ValueError("la lista está vacía")
    menor = lista[0]
    for x in lista[1:]:
        if x < menor:
            menor = x
    return menor
    


def mi_max(lista):
    if not lista:
        raise ValueError("la lista está vacía")
    mayor = lista[0]
    for x in lista[1:]:
        if x > mayor:
            mayor = x
    return mayor
def obtener_promedio(lista):
    if not lista:
        return None
    return sum(lista) / len(lista)

def calcular_mediana(lista):
    if not lista:
        return None
    datos = sorted(lista)
    n = len(datos)
    if n % 2 == 0:
        mediana = (datos[n // 2 - 1] + datos[n // 2]) / 2
    else:
        mediana = datos[n // 2]
    return mediana

def desviacion_estandar(lista):
    if not lista:
        return None
    datos = sorted(lista)
    media = sum(datos) / len(datos)
    suma_cuadrados = sum((x - media) ** 2 for x in datos)
    varianza = suma_cuadrados / len(datos)
    return varianza ** 0.5
    
    

def pedir_numeros():
    numeros = []
    while True:
        entrada = input('Ingresa un número (o "salir" para terminar): ').strip()
        if entrada.lower() in ("salir", "s"):
            break
        try:
            n = float(entrada.replace(",", "."))
            numeros.append(n)
        except ValueError:
            print("Entrada inválida. Ingresa un número válido o 'salir'.")
    return numeros
resp = input("¿Ignorar duplicados? (s/n): ").strip().lower()
ignore = (resp == "s")
def pedir_numeros():
    numeros = []
    while True:
        entrada = input('Ingresa un número (o "salir" para terminar): ').strip()
        if entrada.lower() in ("salir", "s"):
            break
        try:
            n = float(entrada.replace(",", "."))
            if ignore and n in numeros:
                print("Número duplicado ignorado.")
                continue
            numeros.append(n)
        except ValueError:
            print("Entrada inválida. Ingresa un número válido o 'salir'.")
    return numeros

def main():
    nums = pedir_numeros()
    if not nums:
        print("No se ingresaron números.")
        return

    mayor = mi_max(nums)
    menor = mi_min(nums)
    promedio = obtener_promedio(nums)

    print(f"Mayor: {mayor}")
    print(f"Menor: {menor}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Mediana: {calcular_mediana(nums):.2f}")
    print(f"Desviación estándar: {desviacion_estandar(nums):.2f}")


    ## corregido##

if __name__ == "__main__":
    main()
def pedir_numeros(ignore_duplicates=False):
    numeros = []
    vistos = set()  # para comparación rápida si ignore_duplicates True
    while True:
        entrada = input('Ingresa un número (o "salir" para terminar): ').strip()
        if entrada.lower() in ("salir", "s"):
            break
        try:
            n = float(entrada.replace(",", "."))
            if ignore_duplicates:
                key = round(n, 8)              # evita problemas de precisión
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

    print(f"Mayor: {mayor}")
    print(f"Menor: {menor}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Mediana: {calcular_mediana(nums):.2f}")
    print(f"Desviación estándar: {desviacion_estandar(nums):.2f}")

if __name__ == "__main__":
    main()

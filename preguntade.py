def leer_entero(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Entrada inválida. Ingresa un entero.")

def leer_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).replace(",", "."))
        except ValueError:
            print("Entrada inválida. Ingresa un número.")

def filtro_positivos_y_promedio():
    n = leer_entero("¿Cuántos números vas a ingresar? ")
    if n <= 0:
        print("No se ingresaron números.")
        return

    nums = []
    for i in range(n):
        x = leer_float(f"Número {i+1}: ")
        nums.append(x)

    positivos = [x for x in nums if x > 0]

    print(f"\nLista original: {nums}")
    print(f"Números positivos: {positivos}")

    if positivos:
        promedio = sum(positivos) / len(positivos)
        print(f"Promedio de positivos: {promedio:.2f}")
    else:
        print("No hay números positivos. Promedio: N/A")

if __name__ == "__main__":
    filtro_positivos_y_promedio()


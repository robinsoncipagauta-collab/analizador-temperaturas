def obtener_mayor(lista):
        return max(lista)

def obtener_menor(lista):
        return min(lista)

def obtener_promedio(lista):
        return sum(lista) / len(lista)

numero = []
cantidad = int(input("¿Cuántos números vas a ingresar? "))

for i in range(cantidad):
    numero.append(int(input("Dame un número: ")))

print(f"El número mayor es: {obtener_mayor(numero)}")
print(f"El número menor es: {obtener_menor(numero)}")
print(f"El promedio es: {obtener_promedio(numero)}")




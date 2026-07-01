nombres = []
nombres.append("Ana")
nombres.append("Luis")
nombres.append("María")

print(nombres)
numero1= int(input("¿dame un número? "))
numero2= int(input("¿dame un número? "))
numero3= int(input("¿dame un número? "))
numero4= int(input("¿dame un número? "))
numero5= int(input("¿dame un número? "))    


numeros = []
numeros.append(numero1)
numeros.append(numero2)
numeros.append(numero3)
numeros.append(numero4)
numeros.append(numero5)

print(numeros)

Suma = (numero1 + numero2 + numero3 + numero4 + numero5)
print("La suma de los números es: ", Suma)

numero = []
suma = 0

cantidad = int(input("¿Cuántos números vas a ingresar? "))

for i in range(cantidad):
    numero.append(int(input("Dame un número: ")))
    suma = suma + numero[i]
 
print(numero)
print("La suma de los números es: ", suma)


numero = []
suma = 0
cantidad = int(input("¿Cuántos números vas a ingresar? "))

for i in range(cantidad):
    numero.append(int(input("Dame un número: ")))
    suma = suma + numero[i]
    promedio = suma / cantidad
 
print(numero)
print("La suma de los números es: ", suma)
print("El promedio de los números es: ", promedio)


numero = []
cantidad = int(input("¿Cuántos números vas a ingresar? "))

for i in range(cantidad):
    numero.append(int(input("Dame un número: ")))
     
print("Lista:", numero)
print("Mayor:", max(numero))
print("Menor:", min(numero))
print("Suma:", sum(numero))
print("Promedio:", sum(numero) / len(numero))


def despedir(nombre):
    print("Adiós", nombre)

despedir("Ana")
despedir("Luis")


base = int(input("ingresa el número base"))
exp = int(input("ingresa el exponente "))
def cuadrado(exp, base):
    return base ** exp

resultado = cuadrado(exp, base)

print(resultado)



edad = int(input("ingresa la edad"))
def mayor_o_menor(edad):
    if edad >= 18:
        return "Es mayor de edad"
    else:
        return "menor de edad"

print(mayor_o_menor(edad))
## Exception handling ###

numberOne= 5
numbertwo = 1
numbertwo = "1"

# try except

try:
    print(numberOne+ numbertwo)
    print("No se ha profuciodp error")
except:
    print("Se ha producido error")

#try except else

try:
    print(numberOne+ numbertwo)
    print("No se ha profuciodp error")
except:
    print("Se ha producido error")
else:#opcional
    # se ejecuta si no se presenta niguna excepción
    print("La ejecución continua correctamente")
finally:#opcional
     # se ejecuta siempre
     print("La ejecución continua")

#Excepciones por tipo


try:
    print(numberOne+ numbertwo)
    print("No se ha profuciodp error")
except ValueError:
    print("Se ha producido Valueerror")
except TypeError:
    print("Se ha producido Typeerror")

# Captura de la información de la excepción

try:
    print(numberOne+ numbertwo)
    print("No se ha profuciodp error")
except ValueError:
    print("Se ha producido Valueerror")
except TypeError:
    print("Se ha producido Typeerror")
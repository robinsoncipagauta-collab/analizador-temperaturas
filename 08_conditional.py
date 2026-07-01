## Condtionals##

my_condition = False

if my_condition: #Es lo mismo if condiction == True:
    print("Se ejecuta la condición del if")

my_condition = 5*5

if my_condition == 10: 
       print("Se ejecuta la condición del segundo if")
if my_condition > 10 and  my_condition < 20 :
       print("Es mayor que 10 y menor que 20")
elif my_condition == 25:
    print("Es igual a 25")
else:
       print("Es menor o igual que 10 o mayor o igual a 20 o distinto a 25")


print("la ejecución continua")

my_string ="Mi cadena de textooo"

if not my_string:
    print("My cadena de texto  es vacia")

if my_string== "Mi cadena de textooo":
        print("Estas cdenas de texto coincide")
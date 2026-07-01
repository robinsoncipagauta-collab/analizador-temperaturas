## loops.py##

#While

my_condition = 0

while  my_condition < 10:
        print(my_condition)
        my_condition += 2
else: # es opcional
    print("mi condición es igual o mayoa a 10")

print("la ejecución continua")

while  my_condition < 20:
        my_condition += 1
        if my_condition == 15:
            print ("se detiene le ejecución")
            break
        print(my_condition)

print("la ejecución continua")  

# for

my_list= [25,35,45,96,71,15,16,35,31,17]

for  element  in  my_list:
      print(element)

my_tuple= (35,1.63,"Robin", "Cipa", "Robin")

for  element  in  my_tuple:
      print(element)

my_set = {"Robins", "Cipa", 32}

for  element  in  my_set:
      print(element)

my_dict ={"Nombre":"Robins","Apellido":"Cipagauta","Edad":32, "lenguajes": {"Python","swift", "kotlin"},1:1.63}

for  element  in  my_dict.values():
      print(element)
      if element == "Edad":
            break
      print("se ejecuta")
else:
    print("El buncle diccionario a a terminado")  
    
print("la ejecución continua")  

for  element  in  my_dict.values():
      print(element)
      if element == "Edad":
            continue
      print("se ejecuta")
else:
    print("El buncle diccionario a a terminado") 
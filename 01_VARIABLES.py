# VARIABLES

my_string_variable = "My String variable"
print(my_string_variable)

my_int_variable = 5
print(my_int_variable)

my_int_to_str_variable = str(my_int_variable)
print(my_int_to_str_variable)
print(type(my_int_to_str_variable))

my_bool_variable = False
print(my_bool_variable)

#Concatenación de variables en un print
print(print(my_string_variable,my_int_to_str_variable,my_bool_variable))
print("Este es el valor de :",my_bool_variable)

# Algunas funciones del sistema
print(len(my_string_variable))

# variables en una sola línea. ! cuidado de abusar de esta sintaxis!
name, surname, alias, age = "Robin", "Ladino", " Roma", 32
print(" Me llamo :", name, surname, "mi edad es:", age," y mi alias:", alias)

# inputs
"""""
name = input('What is your name?: ')
age = input('How old are you? ')
print(name)
print(age)
"""""
# Cambiamos su tipo
name = 35
age = "Robin"
print(name)
print(age)

# Forzamo el tipo?
address: str = " Mi dirección"
address = True
address = 1.2
print(type(address))
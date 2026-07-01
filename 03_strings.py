### operadores logicos ###
my_string= "mi String"
my_other_string = "Mi  otro String"

print(len(my_string))
print(len(my_other_string ))

print(my_string+"  " +my_other_string)

my_new_line_string = "Este es un -string\n con salto de lineas"
print(my_new_line_string)

my_tab_string = "\tEste es un string con tabulación"
print(my_tab_string)

my_scape_string = "\\tEste es un string \\n escapado"
print(my_scape_string)

# formateo

name, surname, age = "Robins" ,"Cipa", 32

print(" mi nombre es {} {} y mi edad es {}" .format( name, surname, age))
print(" mi nombre es %s %s y mi edad es %d" %(name, surname, age))
print("mi nombre es " +name+"  " +surname+ " y mi edad es" + str(age))
print(f" mi nombre es {name} {surname} y mi edad es {age}")

#Desempaquetado  de caracteres
langauge= "python"
a, b, c, d, e, f = langauge
print(a)
print(e)

# División 

langauge_slice = langauge [1:3]
print(langauge_slice)

langauge_slice = langauge [1:]
print(langauge_slice)

langauge_slice = langauge [-2]
print(langauge_slice)

langauge_slice = langauge [0:6:2]
print(langauge_slice)

#Reverse

reversed_langauge =langauge [::-1]
print(reversed_langauge)

#Funciones del sistema

print(langauge.capitalize())
print(langauge.upper())
print(langauge.count("t"))
print(langauge.isnumeric())
print("1".isnumeric())
print(langauge.lower())
print(langauge.upper().isupper())
print(langauge.startswith("Py"))
## Sets ##

my_set = set()
my_other_set ={}

print(type(my_set))
print(type(my_other_set)) # Inicilmente dice que es un diccionario

my_other_set = {"Robins", "Cipa", 32}
print(type(my_other_set)) 

print(len(my_other_set))

my_other_set.add("Robinla")

print(my_other_set) # un set no es una estructura ordenada

my_other_set.add("Robinla") # un set no admite repetidos

print(my_other_set)

print("Robins" in my_other_set)  
print("Mauricio" in my_other_set)  

my_other_set.remove("Robins")
print(my_other_set)

my_other_set.clear()
print(len(my_other_set))

del my_other_set
#print(my_other_set) NameError: name 'my_other_set' is not defined

my_set = {"Robins", "Cipa", 32}
my_list = list(my_set)
print(my_list)
print(my_list[0])

my_other_set = {"Kotlin", "Swift", "python"}

my_new_set = my_set.union(my_other_set)
print(my_new_set.union(my_new_set).union(my_set).union({"JavaScript", "C#"}))

print(my_new_set.difference(my_set))
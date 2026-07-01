##lists ###

my_list = list()
my_other_list = []

print(len(my_list)) 

my_list= [25,35,45,96,71,15,16,35,31,17]

print(my_list)
print(len(my_list))

my_other_list = [35, 1.62, "Robin", "Torres"]

print(type(my_list))
print(type(my_other_list))

print(my_other_list[0])
print(my_other_list[1])
print(my_other_list[-1])
print(my_other_list[-4])
print(my_list.count(35))
#print(my_other_list[4]) index error "se sale del número de elemento"
#print(my_other_list[-5]) index error "se sale del número de elemento"

age, height, name, surname = my_other_list
print(name)

name, height, age, surname = my_other_list[2],my_other_list[1],my_other_list[0],my_other_list[3]
print(age)

print(my_list+my_other_list)
#print(my_list- my_other_list) index 

my_other_list.append("Robinsas")
print(my_other_list)

my_other_list.insert(1, "Rojo")
print(my_other_list)

my_other_list[1]= "Azul"
print(my_other_list)

my_other_list.remove("Azul")
print(my_other_list)

my_list.remove(35)
print(my_list)

print(my_list.pop())
print(my_list)

my_pop_elemente = my_list.pop(2)
print(my_pop_elemente)
print(my_list)

del my_list[2]
print(my_list)

my_new_list=my_list.copy()

my_list.clear
print(my_list)
print(my_new_list)

my_new_list.reverse()
print(my_new_list)

my_new_list.sort()
print(my_new_list)

print(my_new_list[1:4])

my_list="Hola Python"                      
print(my_list)
print(type(my_list))

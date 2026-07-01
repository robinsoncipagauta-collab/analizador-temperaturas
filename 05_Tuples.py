##Tuples##

my_tuple = tuple()
my_other_tuble = ()

my_tuple= (35,1.63,"Robin", "Cipa", "Robin")
my_other_tuble =(35,26,48)

print(my_tuple)
print(type(my_tuple))

print(my_tuple[0])
print(my_tuple[-1])
#print(my_tuple[4]) Indexerror
#print(my_tuple[-6]) Indexerror

print(my_tuple.count("Robin"))
print(my_tuple.index("Cipa"))
print(my_tuple.index(1.63))

# my_tuple[5]= 1.80 error no se puede cambiar en un tuple

my_sum_tuble = my_tuple + my_other_tuble
print(my_sum_tuble)

print(my_sum_tuble[3:6])

my_tuple=list(my_tuple)
print(type(my_tuple))

my_tuple[4] = "Robinsas"
my_tuple.insert(1, "Amarillo")
my_tuple= tuple(my_tuple)
print(my_tuple)
print(type(my_tuple))

# del my_tuple[2] TypeError: 'tuple' object doesn't support item deletion
del my_tuple
#print(my_tuple) NameError: name 'my_tuple' is not defined
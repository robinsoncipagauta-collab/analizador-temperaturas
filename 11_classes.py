##ClassesS##

class MyEmptyPerson:
    pass

print(MyEmptyPerson())
print(MyEmptyPerson)

class Person:
    def __init__(self, name, surname, alias = "sin alias"):
        self.full_name=f"{name}{surname} ({alias})"
        self.__name = name ## propiedad privada

        def get_name (self):
            return self.__name

    def walk (self):
        print(f"{self.full_name} Está caminando")

my_person = Person("Robin", "Cipagauta")
print(my_person.full_name)
my_person.walk()

my_other_person = Person("Robin", "ladino", "Roma")
print(my_other_person.full_name)
my_other_person.walk()
my_other_person.full_name="Rocas de Sabinas (mata locas)"
print(my_other_person.full_name)

my_other_person.full_name= 666
print(my_other_person.full_name)

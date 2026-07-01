### Function ###

def my_fuction ():
    print("Esto es una función")

my_fuction()
my_fuction()
my_fuction()

def Sum_two_values (first_value,Second_values):
    print(first_value + Second_values)

Sum_two_values(5, 7)
Sum_two_values(53242, 74424)
Sum_two_values("5", "7")
Sum_two_values(1.33, 5.2)

def Sum_two_values_with_return (first_value,Second_values):
   my_sum = first_value,Second_values
   return my_sum

my_result = Sum_two_values(1.33, 5.2)
print(my_result)

my_result = Sum_two_values_with_return(10, 5)
print(my_result)

def print_name (name, surnames):
    print(f"{name} {surnames}")

print_name(surnames="Robin", name="cipa")

def print_name_with_default (name, surnames, alias="Sin alias"):
    print(f"{name} {surnames} {alias}")

print_name_with_default ("Robins", "Cipa", "Romas")
print_name_with_default ("Robins", "Cipa")

def print_texts(*texts):
   for text in texts:
    print(text)

print_texts("holas", "python", "Romas")

def print_upper_texts(*texts):
   for text in texts:
    print(text.upper())

print_upper_texts("holas", "python", "Romas")
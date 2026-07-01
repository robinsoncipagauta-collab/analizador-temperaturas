#octal_hexadecimal.py

def to_octal_and_he(decimal:int):

    current_decimal = decimal

   #Octal
    octal= ""
    while current_decimal > 0:
        octal = str(current_decimal % 8) + octal
        current_decimal //= 8

    octal = 0 if octal == " " else octal
    print(f"{decimal} en octal es {octal}")
          
    current_decimal = decimal

   # Hexade 
    hexa_values = "0123456789ABCDEF"
    hexa = ""
    while current_decimal > 0:
        hexa = hexa_values[current_decimal % 16] + hexa
        current_decimal //= 16

    octal = 0 if hexa == " " else hexa
    print(f"{decimal} en hexa es {hexa}")

to_octal_and_he(0)
to_octal_and_he(1000)

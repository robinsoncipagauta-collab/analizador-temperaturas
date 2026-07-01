##Viernes13.py
 #Crea una función que sea capaz de detectar si existe un viernes 13 en el mes y el año indicados.
 #La función recibirá el mes y el año y retornará verdadero o falso.

import datetime

def friday13(year: int, month:int):
    return datetime.date(year,month,13).weekday()==4


print(friday13(2026,3))

#Adivina_la_palabara.py

import random

word = ["imposible", "baluarte", "gimnasio"]
word = random.choice(word) #selección de una letra aleatoria
hidden_letters=int(len(word)*0.6) # solo aparece el 60% de la plabra por lo cual se multiplica por el 0.6 y se convierte.
hidden_position= random.sample(range(len(word)), hidden_letters)

hidden_word =""
for index, letter in enumerate (word):
    hidden_word += "_" if index in hidden_position else letter

attempts = 5



while attempts > 0:
    print(f"Adivina la plabara: {hidden_word}\nTienes {attempts}intentos.")

    text=input('Introduce una letra o la solución completa ')

    if attempts == 0:
        print(f'Has perdido, la palabara era {word}.')

    if len(text) == 1:
        new_hidden_word =""
        success = False
        for index, letter in enumerate(word):
            if text == letter and hidden_word[index]=="_":
                new_hidden_word += text
                success = True
            else:
                new_hidden_word += hidden_word[index]

        hidden_word = new_hidden_word

        if success:
            if word == hidden_word:
                print(f'¡has acertado, la palbara oculta era {word}')
                break
            else:
                print('¡has acertado la letra')

        else:
            print("letra no encontrada")
            attempts-= 1
    
    elif len(text) == len(word):
        if text==word:
            print(f'¡has acertado, la palbara oculta era {word}')
            break
        else:
            print("la palabra no es correcta")
            attempts -= 1
    else:
        print("Texto invalido")

if attempts == 0:
    print(f'Has perdido. las plabra oculta era {word}.')

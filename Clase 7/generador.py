INITIAL_NUMBER = 33
STOP_NUMBER = 126


def generate_password(tamano,posicion):
    palabras = INITIAL_NUMBER
    iteraciones = 0
    letra_piv = [INITIAL_NUMBER] * posicion
    while iteraciones <= (STOP_NUMBER - INITIAL_NUMBER):
        yield chr(letra_piv) + chr(palabras)
        iteraciones += 1
        palabras +=1

for symbol in generate_password(2,1):
    print(symbol)



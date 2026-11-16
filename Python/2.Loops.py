print ("Estructuras Repetitivas")

# For

for i in range(1, 11):
    print(f'Numero: {i}')

for letra in "Hola Mundo":
    print(f'Letra: {letra}')


# While 

contador = 1
while contador <= 10:
    print(f'Intento {contador}')
    contador += 1 

# Do While

while True:
    numero = int(input("Ingrese un numero mayor a 0: "))
    if numero > 0:
        break
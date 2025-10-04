# Variável global
contador = 0

def incrementar():
    global contador   # Dizendo ao Python que vamos usar a variável global
    contador += 1
    print("Contador:", contador)

# Chamando a função várias vezes
incrementar()  # Contador: 1
incrementar()  # Contador: 2
incrementar()  # Contador: 3
incrementar()  # Contador: 4
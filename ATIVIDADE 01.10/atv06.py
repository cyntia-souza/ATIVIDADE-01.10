from unittest import result


def mostrar_dobro(numero):
    resultado = numero * 2
    print("O dobro é:", resultado)

# Chamando a função
mostrar_dobro(5)

# Tentando acessar a variável resultado fora da função
print(result)  # Vai dar erro

def analisar_lista(lista):
    soma = sum(lista)          # soma de todos os números
    maior = max(lista)         # maior número
    return (soma, maior)       # retorna uma tupla

# Exemplo de uso
numeros = [5, 10, 3, 8, 12]
resultado = analisar_lista(numeros)

print("Soma:", resultado[0])   # 38
print("Maior número:", resultado[1])  # 12

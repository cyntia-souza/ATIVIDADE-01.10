def contar_vogais(texto):
    vogais = "aeiouAEIOU"   # lista de vogais maiúsculas e minúsculas
    contador = 0
    for letra in texto:
        if letra in vogais:
            contador += 1
    return contador

# Exemplos de uso
print(contar_vogais("Python"))        # 1 (o)
print(contar_vogais("Programação"))   # 4 (o, a, a, o)
print(contar_vogais("Olá, Mundo!"))   # 4 (O, a, u, o)

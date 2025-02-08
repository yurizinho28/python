import string
from random import random, choice

caracteres = string.ascii_letters
caracteres += string.digits
caracteres += string.punctuation
#caracteres_normais = string.ascii_letters
#numeros = string.digits
#caracteres_especiais = string.punctuation
tamanho = 4
senha = ''

for c in range(tamanho):
    senha += choice(caracteres)
print(senha)
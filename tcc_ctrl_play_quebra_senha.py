import string
import time
from itertools import combinations_with_replacement

def tempo_e_cia():
    digitos = string.ascii_letters
    digitos += string.digits
    digitos += string.punctuation
    tamanho = 4
    inicio = time.time()
    total_senhas = quebra_senha(digitos, tamanho)
    fim = time.time()

    return f'\nótimo, consegui fazer {total_senhas} senhas diferentes em {fim-inicio:.2f} segundos!'

def quebra_senha(digitos, tamanho):
    c = combinations_with_replacement(digitos, tamanho)
    return len(list(c))

print(tempo_e_cia())

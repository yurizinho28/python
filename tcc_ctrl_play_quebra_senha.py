import string
import time
from itertools import combinations_with_replacement

def tempo_e_cia():
    digitos = string.ascii_letters
    digitos += string.digits
    digitos += string.punctuation
    tamanho = 4
    inicio = time.time()
    quebra_senha(digitos, tamanho)
    fim = time.time()

    return 'em ' + str(fim - inicio) + ' segundos'

def quebra_senha(digitos, tamanho):
    c = combinations_with_replacement(digitos, tamanho)

    return 'fui capaz de gerar ' + str(len(list(c))) + 'senhas'
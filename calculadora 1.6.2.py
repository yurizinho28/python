import math

def adicao(a,b):
  r=a+b
  print(f'A soma é {r}')
def subtracao(a,b):
  r=a-b
  print(f'O subtraçao é {r}')
def divisao(a,b):
  r=a/b
  print(f'O quiocente é {r}')
def multiplicacao(a,b):
  r=a*b
  print(f'O produto é {r}')
def perimetro(a,b,c,d,m):
  r=a+b+c+d
  print(f'O perímetro é {r}{m}')
def area(a,b,m):
  r=a*b
  print(f'A área é {r} {m}²')
def area_triangulo(a,b,m):
  r=(a*b)/2
  print(f'A área é {r} {m}²')
def equacao_2_grau():
  a = float(input('Insira o valor de A: '))
  b = float(input('Insira o valor de B: '))
  c = float(input('Insira o valor de C: '))
  print(f'Equação: {a}x² + {b}x + {c} = 0')

  print(f'A = {a}\nB = {b}\nC = {c}\n') 

  #delta
  Del=(b**2)-(4*a)*c
  print(f'Δ = {Del}\n')

  if Del < 0:
    print('A equação não possui raíze real.')
  else:
    x1 = (-b + math.sqrt(Del)) / (2*a)
    x2 = (-b - math.sqrt(Del)) / (2*a)
    print(f'-{b} ± √{Del}\n────────────\n 2 x {a}\n')
    print(f'X1 = {x1}\nX2 = {x2}')

def fatorial():
    n = int(input('Insira o número que deseja calcular o fatorial: '))
    if n < 0:
        print("Fatorial não definido para números negativos.\n\n")
    else:
        print(f"{n}! = {math.factorial(n)}\n\n")

print('\nBem vindo a calculadora de terminal.\n\nCaso use unidades de medida, não coloque a unidade junto com o número.\nCaso use números decimais, use ponto(.) ao invés de vírgula(,).\n')

v=True

while v:
  opr=str(input('Qual operação você deseja fazer?:\n \n 1=adição \t 2=subtração \t 3=divisão \t 4=multiplicação \t 5=perímetro \t 6=área \t 7=Equação de 2° grau \t 8=Fatorial\n')) #\t 9=notação cientifica\n))

  if opr == "1":
      a=float(input('insira a parcela: '))
      b=float(input('insira a outra parcela: '))
      adicao(a,b)
  elif opr == "2":
      a=float(input('insira o minuendo: '))
      b=float(input('insira o subtraendo: '))
      subtracao(a,b)
  elif opr == "3":
      a=float(input('insira o dividendo: '))
      b=float(input('insira o divisor: '))
      divisao(a,b)
  elif opr == "4":
      a=float(input('insira o fator: '))
      b=float(input('insira outro fator: '))
      multiplicacao(a,b)
  elif opr == "5":
      m=input('Qual unidade de medida está sendo usada? ')
      a=float(input('insira a medida do 1º lado: '))
      b=float(input('insira a medida do 2º lado: '))
      c=float(input('insira a medida do 3º lado: '))
      d=float(input('insira a medida do 4º lado: '))
      perimetro(a,b,c,d,m)
  elif opr == "6":
      triangulo=int(input('A figura é um triângulo? \n 1=Sim \t 2=Não\n'))
      if triangulo == 1:
        m=input('insira unidade de medida está sendo usada: ')
        a=float(input('Insira a base: '))
        b=float(input('Insira a altura: '))
        area_triangulo(a,b,m)
      elif triangulo == 2:
        m=input('Qual unidade de medida está sendo usada: ')
        a=float(input('Insira a base: '))
        b=float(input('Insira a altura: '))
        area(a,b,m)
  elif opr == "7":
     equacao_2_grau()
  elif opr == "8":
      fatorial()

  # elif opr == 9:
  #   m=input('Qual unidade de medida está sendo usada? ')
  #   b=input('Insira o expoente de 10: ')
  #   a=input('Insira o número a ser multiplicado: ')
  #   notacao_cientifica(a,b,m)  
  else:
    print('Operação inválida. Você pode inserir os números:\n \n 1 (Para realizar o calculo de adição) \n 2 (Para realizar o calculo de subtração) \n 3 (Para realizar o calculo de divisão) \n 4 (Para realizar o calculo de multiplicação) \n 5 (Para realizar o calculo de perímetro) \n 6 (Para realizar o calculo de área) \n 7 (Para realizar o calculo de equação de 2° grau) \n 8 (Para realizar o calculo de fatorial)') #\n 9 (Para realizar o calculo de notação cientifica)\n')

  end=int(input('Deseja continuar? \n 1=Sim \t 2=Não\n'))
  if end == 2:
      print('Obrigado por usar.')
      break
  else:
      v=True
from math import floor, ceil, trunc
n = float(input('Digite uma dízima:'))
print(f'A porção inteira do número é: {trunc(n)};\nO número arredondado para cima é: {ceil(n)}; \nO número arredondado para baixo é: {floor(n)}; \nO número arredondado é: {round(n)}')
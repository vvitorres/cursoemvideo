from math import sqrt, pow, hypot
co = float(input('Digite o cateto oposto: '))
ca = float(input('Digite o cateto adjacente: '))

h = pow(co, 2) + pow(ca, 2)
hip = sqrt(h)

'''ou: hip = hypot(co, ca)'''
print(f'A hipotenusa é: {round(hip,2)}')


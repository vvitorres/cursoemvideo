n1 = float(input('Digite a sua nota do primeiro bimestre: '))
n2 = float(input('Digite a sua nota do segundo bimestre: '))
n3 = float(input('Digite a sua nota do terceiro bimestre: '))
n4 = float(input('Digite a sua nota do quarto bimestre: '))

m = (n1 + n2 + n3 + n4)/4
print(f'\nA sua média é: {m:.1f}')

if m>=6:
    print('Parabéns, você foi aprovado!')

else:
    print('Meus pêsames, você foi reprovado.')
import random
a1 = input('Primeiro aluno: ')
a2 = input('Segundo alunoo: ')
a3 = input('Terceiro aluno: ')
a4 = input('Quarto aluno: ')
s = random.randint(1, 4)

if s == 1:
    print(f'\nO aluno sorteado foi: {a1}')

elif s==2:
    print(f'\nO aluno sorteado foi: {a2}')

elif s==3:
    print(f'\nO aluno sorteado foi: {a3}')

elif s==4:
    print(f'\nO aluno sorteado foi: {a4}')
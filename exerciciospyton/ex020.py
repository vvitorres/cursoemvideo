from random import choice
print('Digite o nome de quatro alunos para sortear a ordem de apresentação:')
a1 = str(input('Primeiro nome: '))
a2 = str(input('Segundo nome: '))
a3 = str(input('Terceiro nome: '))
a4 = str(input('Quarto nome: '))
lista_alunos = [a1, a2, a3, a4]
tamanho_lista = len(lista_alunos)
po = 1
print('\n')
while tamanho_lista > 0:
    aluno_sorteado = choice(lista_alunos)
    print(f'O {po}º aluno  a apresentar é: {aluno_sorteado}')
    tamanho_lista -= 1
    lista_alunos.remove(aluno_sorteado)
    po += 1
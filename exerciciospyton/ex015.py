print('o aluguel do carro custa R$60 por dia e R$0,15 por Km rodado.')
km = float(input('Quantos quilômetros o carro percorreu? '))
dia = int(input('Quantos dias você ficou com o carro?'))
vkm = km * 0.15
vdia = dia * 60
vt = vkm + vdia
print(f'O valor total do aluguel do ficou de R${vt:.2f}.')

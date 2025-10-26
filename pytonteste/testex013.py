p = float(input('Qual é o valor do produto? R$'))
av = p - (p * 10/100)
car = p + (p * 8/100)
print(f'A vista o produto vale R${av:.2f} com o desconto de 10%.\nNo cartão o produto vale R${car:.2f} com o acréscimo de 8%.')
p = float(input('Qual é o preço do produto sem o desconto? '))
d = p*(5/100)
vt = p-d
print(f'O produto custava R${p:.2f} após o desconto de 5% equivalente a R${d:.2f}, o produto passou a custar R${vt:.2f}')

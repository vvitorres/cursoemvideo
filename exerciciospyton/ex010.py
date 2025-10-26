r = float(input('Quantos reais você quer converter para Dólar? R$'))
print(f'R${r} equivale a US${r/5.76:.2f}')
d = float(input('Quanto dólares você quer converter para Real? US$'))
print(f'US${d} equivale a R${d*5.76:.2f}')
s = float(input('Qual é o seu salário sem o reajuste? R$'))
al = s * 15 / 100
sa = s + al
print(f'O seu saláro antes do almento era R${s:.2f}, após o almento de 15% equivalente a R${al:.2f}, o salário ficou R${sa:.2f}.')
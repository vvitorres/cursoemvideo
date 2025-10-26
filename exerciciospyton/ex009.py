n = float(input(f'Digite algum número para saber a tabuada dele: '))
print('\nA tabuada desse número é:')
print('_'*30)
for t in range(0, 11):
    print(f'    {n} x {t:2} = {n*t:<14}|')
print('_'*30)
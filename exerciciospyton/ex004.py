n = input('Digite alguma coisa:')

print(f'O tipo primitivo desse valor é: {type(n)}\n')
print(f'Esse valor comtem somente números e letras? {n.isalnum()}')
print(f'Esse valor contem somente letras? {n.isalpha()}')
print(f'Esse valor contem somente números? {n.isnumeric()}')
print(f'Esse valor contem letras maiúsculas? {n.isupper()}')
print(f'Esse valor contem só letras minúsculas? {n.islower()}')
print(f'Esse valor só contem espaços? {n.isspace()}')
print(f'Esse valor é capitalizado? {n.istitle()}')
print(n.isdecimal())
print(n.isascii())
print(n.isdigit())
print(n.isidentifier())
print(n.isprintable())


print(n.__init_subclass__())
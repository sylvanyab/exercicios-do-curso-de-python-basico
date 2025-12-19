primeiro = int(input('1° termo da PA: '))
razao = int(input('Razão da PA: '))
termo = primeiro
c= 1 
while c <= 10:
    print(f'{termo} → ', end='')
    termo = termo + razao
    c += 1 
print('Fim')
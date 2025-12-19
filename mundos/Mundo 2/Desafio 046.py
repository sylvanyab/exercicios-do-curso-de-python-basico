from time import sleep
print('\033[1;33;45m{:-^40}\033[m'.format(' CONTAGEM REGRESSIVA '))
print('\033[1;35m')
for c in range(10, -1, -1):
    sleep(1)
    print(c)
print()
print('\033[1;33m\|/ POW! POW! POW! \|/ ')
lockdown = True

# é chamado ternário por ter 3 partes
# Lê-se: se lockdown for true, estamos em casa, caso contrário, 'uhuuu'
status = 'Em casa' if lockdown else 'uhuuu'
print(f'O status é: {status}')

lockdown = False
grana = 30
# nesse caso, irá continuar 'em casa', pois apesar de lockdown ser
status = 'Em casa' if lockdown or grana <= 100 else 'ihuuu'
# falso, o 'or' implica que grana < 100 também resulta em ficar em casa
print(status)

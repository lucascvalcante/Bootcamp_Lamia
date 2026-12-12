a = 'valor'
a = 0
a = -0.1
a = '' #vazia
a = ' ' #nesse caso existe, pois é um espaço em branco
a = [] #lista vazia, falsa
a = () #tupla vazia, falsa

#Se 'a' existe, entra no primeiro bloco
if a:
    print('Existe!')
else: #se não, entra aqui
    print('Não existe ou zero ou vazio...')
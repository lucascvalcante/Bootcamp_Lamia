#cria uma tupla com nomes
nomes = ('Ana', 'Bia', 'Gui', 'Leo', 'Ana')

print('Bia' in nomes) #irá imrpimir 'true' pois o nome está contido na tupla

print(type(nomes)) #imprime o tipo 'tupla'
print(nomes) #imprime os elementos da tupla
print(nomes[0]) #imprime o primeiro elemento

print(nomes[0:2]) #imprime os elementos do primeiro ao terceiro, sem incluir o terceiro

x = ('Bia')
print(type(x)) #irá imprimir apenas como 'string'
x = ('Bia',) 
print(type(x)) #com a ',' ele será considerado uma tupla

print(nomes[1:-1]) #pega da posição de índice 1 até a penúltima, sem incluir o último
print(nomes[2:]) #pega todos a partir do segundo índice
print(nomes[:-2]) #pega todo até o antepenúltimo

print(len(nomes))

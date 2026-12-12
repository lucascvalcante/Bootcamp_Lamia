print({1, 2, 3}) #Imprime o conjunto
print(type({1, 2, 3})) #Imprime o tipo do conjunto, 'set'
print({1, 2, 3, 3, 3}) #Importante: clase set não aceita elementos duplicados, eles serão removidos na impressão

conj = {1, 2, 3, 3, 3, 3} 
#print(conj[1]) #conjunto não é indexável, então não é possível acessar os elementos dessa forma
print(conj)
print(len(conj))
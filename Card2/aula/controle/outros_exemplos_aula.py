pessoas = ['Gui', 'Rebeca']
adj = ['Sapeca', 'Inteligente']

for p in pessoas: #for aninhado, vai percorrer cada uma das pessoas em 'p' 
    for a in adj: #percorre todo os adjetivos
        print(f'{p} é {a}!') #imprime cada pessoa com os dois adjetivos

#Laço vazio não pode ser definido, então é necessário colocar pass
for i in [1, 2, 3]:
    pass 

for i in range(1, 11): #i de 1 até 11(excluindo o 11)
    if i % 2 == 1: #módulo de i / 2
        continue #entra aqui se o valor % 2 for 1(ou seja, ímpar), continua o for
    print(i) #se chegar aqui é par e imprime

for i in range(1, 11):
    if i == 5:
        break #se i for igual a 5, o 'break' quebra o laço
    print(i)

#'continue' para a repetição e vai pra próxima, enquanto 'break' sai do laço

print('Fim!')
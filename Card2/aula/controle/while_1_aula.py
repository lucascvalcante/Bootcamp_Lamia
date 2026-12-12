x = 0

total = 0

while x != -1: #não tem uma quantidade determinada de repetições igual no for
    x = float(input('Informe um número ou -1 para sair: '))
#repete uma quantidade de vezes indeterminada até sair do bloco

print('fim')

qtd = 0
nota = 0

#esse while tem a mesma ideia do anterior, são recebidas notas e quando o usuário digita -1, sai do loop
while nota != -1:
    nota = float(input('Informe a nota dos alunos ou -1 para sair: ')) #recebe a nota do usuário
    if nota != -1: #se a nota não for menos um, vai somar a quantidade total de notas e no total
        qtd += 1 #qtd = qtd + 1
        total += nota #total = total + nota

print(f'A média dos alunos foi: {total/qtd}')  #imprime a media

#mesma ideia de um for que imprime de 10 até 0, nesse caso um for é mais efetivo
x = 10
while x:
    print(x)
    x -= 1

print('Fim')
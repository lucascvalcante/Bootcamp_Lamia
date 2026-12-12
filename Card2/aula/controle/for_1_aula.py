for i in range(10): #operação for, nesse caso 'i' irá assumir cada um dos valores de 0 até 10(excluindo o 10) e printar
    print(i)

for i in range(1, 11): #nesse caso ele inicia de 1 e vai até 11(excluindo o 11)
    print(i)

for i in range(1, 100, 7): #aqui ele irá de 1 até 100, mas pulado de 7 em 7
    print(i)

for i in range(20, 0, -5): #aqui ele começa em 20 e vai até 0, subtraindo de 5 em 5
    print(i)

nums = [2, 4, 6, 8]

for n in nums: #percorre os elementos da lista e printa
    print(n)

texto = 'Python é muito massa'

for letra in texto: #printa todas as letras do texto
    print(letra, end=' ') #nova forma de printar, adicionando um outro parâmetro que impede a troca de linha automática, nesse caso, a substitui por um ', '
print(' ')

for n in {1, 2, 3, 4, 4, 4}: #percorre e printa os valores no conjunto, ignorando os repetidos
    print(n, end=' ')
print(' ')

produto = {
    'nome': 'Caneca',
    'preco': 5.60,
    'desconto': 0.5
}

for ch in produto: #ch representa key, então percorre todos os atributor do dicionário produto
    print(ch, '=', produto[ch]) #imprime o atributo e todos os valores referentes a eles

for ch, valores in produto.items(): #dessa forma, pega os valores direto
    print(ch, '=', valores)

for valores in produto.values(): #nesse caso, pega apenas os valores, os atributos não
    print(valores, end=' ') 
print()

for ch in produto.keys(): #aqui, pega apenas os atributos, não pega os valores
    print(ch, end=' ')
print()
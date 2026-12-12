# uma lista de dicionários simulando um estoque de supermercado, com nome dos produtos e preço 
estoque = [
    {'nome': 'arroz', 'preco': 8.90},
    {'nome': 'feijão', 'preco': 7.60},
    {'nome': 'sobrecoxa', 'preco': 12.90},
    {'nome': 'maçã', 'preco': 4.90},
    {'nome': 'água', 'preco': 3.50},
    {'nome': 'chocolate', 'preco': 5.90},
]

# função que lista todos os produtos do estoque
def listar_produtos():
    for produto in estoque: # percorre a lista 'estoque'
        print(f'{produto['nome']} - R${produto['preco']}') # para cada produto, imprime seu nome e preço


# função que lista todos os códigos de compra. No caso, os códigos são os índices de cada produto na lista
def listar_codigo_compra():
    n = 0 # n que representa o índice de cada produto
    for produto in estoque: # percorre a lista de produtos, o estoque 
        print(f'{n} - {produto['nome']}') # imprime o índice do produto + seu nome
        n += 1 # anda com o índice

#lista 'carrinho', representa os pedidos que o consumidor vai comprar
carrinho = []


# função que adiciona produtos ao carrinho
def adicionar_carrinho():
    n = int(input(f'Informe o código do produto para adicioná-lo ao carrinho: ')) # lê do usuário o índice 'n' do produto que ele vai pedir
    carrinho.append(estoque[n]) # adiciona o produto que o consumidor pediu a lista carrinho, baseado no índice 'n' 


# imprime o carrinho de compras atual, ou seja, a lista com os produtos que já foram pedidos
def mostrar_carrinho():
    n = 0
    print('Carrinho atual: ')
    for produto in carrinho: # percorre a lista de produtos já pedidos
        print(produto['nome']) # imprime o nome de cada produto
        n += 1 # conta quantos produtos já foram adicionados

    # imprime o total de produtos adicionador até agora
    print(f'Total: {n} produtos')


# index que o usuário informa para navegar no sistema de supermercado
index = 0


# enquanto o usuário não digitar 4, não sai do sistema
while index != 4:
    index = int(input('1 - Informar estoque\n2 - Adicionar ao carrinho\n3 - Mostrar carrinho\n4 - Finalizar pedido\n'))
    if index == 1: # se digita 1, cai nesse bloco
        listar_produtos() # chama a função que lista os produtos
        continue
    elif index == 2:
        listar_codigo_compra() # chama a função que lista os códigos de cada produto
        adicionar_carrinho() # chama a função que adiciona um produto no carrinho
        continue
    elif index == 3:
        mostrar_carrinho() # chama a função que mostra o carrinho de compras atual
        continue
    elif index == 4:
        break # se digita 4, quebra a iteração 
    else:
        continue


# imprime como ficou o carrinho final
print('Carrinho final:') 
for produto in carrinho: # percorre a lista de produtos final
    print(produto['nome']) # imprime o nome de cada produto que foi pedido


# função que soma o valor total da compra
def somar():
    total = 0
    for produto in carrinho: # percorre a lista de produtos do carrinho
        total += float(produto['preco']) # transforma em float cada preço lido da lista de dicionários e adiciona em total
    return total


preco_final = somar()

print(f'Preço total: R${preco_final}') 



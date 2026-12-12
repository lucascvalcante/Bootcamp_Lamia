from functools import reduce


def somar_nota(delta):  # função parcial que recebe o que você quer somar na nota, não ficando fixo em um número
    def calc(nota):
        return nota + delta
    return calc


def mais_um_meio(nota):  # função que será passada ao map, soma 1,5 em cada nota
    return nota + 1.5


notas = [6.4, 7.8, 5.8, 8.4]
# transforma uma lista em outra lista usando o map, que executa alguma função sobre os elementos da lista passada
notas_finais = list(map(mais_um_meio, notas))

# o resultado da chamada é uma função, essa função será passada para o map que irá gerar a outra lista com as notas finais somadas 1.5
notas_finais2 = list(map(somar_nota(1.5), notas))

print(notas_finais2)
print(notas_finais)


def somar(a, b):
    return a + b


# o 'reduce' intera com uma função sobre a lista 'notas' e armazena o valor acumulado em 'total. O terceiro parâmetro '0' representa o valor inicial da contagem
total = reduce(somar, notas, 0)
print(total)


# for i, nota in enumerate(notas): #percorre os índices e as notas, tem que usar o enumerate porque só passando a lista de notas não é possível pegar os índices
#     notas[i] = nota + 1.5 # em cada índice, soma 1,5 nas notas

# print(notas)

# for i in range(len(notas)): # percorre todos os índices a partir do tamanho da lista
#     notas[i] = notas[i] + 1.5 # aqui acessa as notas apenas por índices
# print(notas)

from functools import reduce

# uma lista de dicionários
alunos = [
    {'nome': 'Ana', 'nota': 7.2},
    {'nome': 'Breno', 'nota': 8.1},
    {'nome': 'Claudia', 'nota': 8.7},
    {'nome': 'Pedro', 'nota': 6.4},
    {'nome': 'Rafael', 'nota': 6.7},
]

# 'lambda' é uma função sem nome, então é possível criar uma função anônima de uma única linha que pode ser definida em uma variável, nesse caso, 'aluno_aprovado'
aluno_aprovado = lambda aluno: aluno['nota'] >= 7
aluno_honra = lambda aluno: aluno['nota'] >= 9

# nessa função lambda, ela retorna o valor da nota de um aluno 
obter_nota = lambda aluno: aluno['nota']
somar = lambda a, b: a + b # usa o lambda para obter a soma a + b


# passamos o índice do aluno para que a funçao retorne sua nota, nesse caso, a nota de Claudia
print(obter_nota(alunos[2]))

# 'filter' filtra a minha lista baseado na função enviada como parâmetro, nesse caso, vai criar uma nova lista apenas com os alunos aprovados
alunos_aprovados = list(filter(aluno_aprovado, alunos))
# alunos_honra = list(filter(aluno_honra, alunos))

#map intera na lista de alunos aprovados com a função 'obter nota', para criar uma nova lista contendo todas as notas dos alunos
notas_alunos_aprovados = list(map(obter_nota, alunos_aprovados))

# usa o reduce para criar uma nova lista com a soma das notas dos alunos aprovados
total = reduce(somar, notas_alunos_aprovados, 0)

# ponto importante: em nenhum momento modifica-se as listas originais, apenas criam-se novas listas com alterações baseadas nas listas originais

print(notas_alunos_aprovados)
print(alunos_aprovados)
print(alunos)
print(total)
print(total / len(notas_alunos_aprovados))
# print(alunos_honra)


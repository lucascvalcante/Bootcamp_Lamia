from functools import reduce

# uma lista de dicionários
alunos = [
    {'nome': 'Ana', 'nota': 7.2},
    {'nome': 'Breno', 'nota': 8.1},
    {'nome': 'Claudia', 'nota': 8.7},
    {'nome': 'Pedro', 'nota': 6.4},
    {'nome': 'Rafael', 'nota': 6.7},
]


somar = lambda a, b: a + b  # usa o lambda para obter a soma a + b


# gera uma lista com as notas de todos os alunos aprovaddos
alunos_aprovados = [aluno for aluno in alunos if aluno['nota'] >= 7]
print(alunos_aprovados)

# obtém as notas dos alunos aprovados com a iteração 'for' dentro de uma lista
notas_alunos_aprovados = [aluno['nota'] for aluno in alunos_aprovados]
print(notas_alunos_aprovados)

# usa o reduce para criar uma nova lista com a soma das notas dos alunos aprovados
total = reduce(somar, notas_alunos_aprovados, 0)

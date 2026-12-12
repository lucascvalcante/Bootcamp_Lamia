# PEP = proposta de melhoria do pyhton

def soma(*nums):  # recebe vários númemeros
    total = 0
    for n in nums:  # percorre os números
        total += n  # realiza o somatório
    return total


# kwargs = argumentos nomeados, recebe um dicionário como parâmetro
def resultado_final(**kwargs):
    # recebe status aprovado se a nota for maior ou igual a 7, caso contrário é reprovado
    status = 'aprovado(a)' if kwargs['nota'] >= 7 else 'reprovado(a)'
    return f'{kwargs['nome']} foi {status}'
# kwargs['nome'] acessa a chave do atributo 'nome'

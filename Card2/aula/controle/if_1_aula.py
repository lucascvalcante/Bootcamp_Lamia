nota = float(input('Informe a nota do aluno: ')) #recebe do usuário uma nota e ja converte pra float
comportado = True if input('Comportado? (y/n): ') == 'y' else False #Complemento utilizando um padrão ternário 

if nota >= 9 and comportado: #operador relacional, se for verdadeiro vai executar o bloco e sentenças
    print('Passou')
    print('Quadro de honra')
elif nota >= 7: #se a nota nao for maior ou igual a sete, mas for maior ou igual a 7, entra nesse bloco
    print('Aprovado')
elif nota >= 5.5:
    print('Recuperação')
elif nota >= 3.5:
    print('Recuperação + trabalho')
else: #se não, entra aqui, e o aluno é reprovado
    print('Reprovado')
#se ele executar um dos blocos, não vai executar os outros

print(f'Nota: {nota}')



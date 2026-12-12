# usado para dizer que esse arquivo vai ser lido pelo interpretador do python
#!python3

# impressão inicial
# print("Bem vindo!")

# vai importar o caminho 'pacote>sub>arquivo' e imprimir as chamadas de lá
# import pacote.sub.arquivo

# print(__name__) #ele printa o nome do módulo "main"
# print(__package__) #vai printar 'none', já que não tem nenhum pacote

# importa o arquivo e vai printar o resultado de lá
# import tipos.variaveis

# Outra forma de importar o arquivo e imprimir sua chamada
# from tipos import variaveis
# from tipos import basicos_aula
# from tipos import lista_aula
# from tipos import tuplas_aula
# from tipos import conjuntos_aula
# from operadores import unarios_aula
# from operadores import aritmeticos_aula
# from operadores import atribuicao_aula
# from operadores import logicos_aula
# from operadores import ternario_aula
# from controle import if_1_aula
# from controle import if_2_aulas
# from controle import for_1_aula
# from controle import while_1_aula
# from controle import outros_exemplos_aula

from funcoes import basico_aula

# basico_aula.saudacao('Maria') #importa a função saudação do módulo 'basico', envia uma string como parâmetro
# basico_aula.saudacao() #função padrão
# basico_aula.saudacao('João', 33) #passa os dois parâmetros
# basico_aula.saudacao(idade = 33) #passa apenas a idade

# O python não sobrecarrega métodos, é possível existir 2 funções com o mesmo nome no mesmo módulo que possuem parâmetros diferentes que as diferencie

# a = basico_aula.soma_e_multiplicacao(x = 10, a = 2, b = 3) #recebe o retorno da função
# print(a) #printa o retorno

# b = basico_aula.soma_e_multiplicacao(x=20, a=3, b=7)
# resultado = a+b
# print(resultado)

from funcoes import args_aula
# passa os argumentos como uma tupla
# args_aula.soma(1)
# args_aula.soma(1, 2, 3 )
# esse é um exemplo de 'pack', pois empacotamos 7 parâmetros dentro de uma tupla
# s = args_aula.soma(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# print(s)

# nesse caso o 'pack' foi dentro de um dicionário
# resultado = args_aula.resultado_final(nome='Pedro', nota=6.3)
# print(resultado)

# from funcoes import funcionais_aula
# from funcoes import map_reduce_aula
# from funcoes import lambdas_aula
# from funcoes import comprehension_aula
# from oo import produto_aula
# from oo import heranca_aula
from oo import membros_aula
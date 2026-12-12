# def saudacao(): #caso uma função seja vazia, deve conter o pass, no caso o bloco da função sempre vai definir ela
#     pass

# função que retorna um 'bom dia'. 'Def' é colocado em python para representar uma função
def saudacao(nome='Pessoa', idade=20):
    # é possível passar um parâmetro padrão, para caso o usuário não passe nenhum parâmetro, a função funcione com o padrão
    print(f'Bom dia {nome}! Você nem parece ter {idade} anos!')

# def saudacao():
#     print('Boa tarde')


# imprime 'main' caso o programa seja executado diretamente em 'basico_aula'. Se o programa for executado pelo main, irá imprimir o nome do pacote 'funcoes.basico_aula'
print(__name__)

# podemos utilizar isso em um bloco if executar algo de forma diferente dependendo de onde o programa está sendo executado
if __name__ == '__main__':
    saudacao('Ana', idade=30)

# retorna um valor a partir da operação realizada na função


def soma_e_multiplicacao(a, b, x):
    return a + b * x
# é muito mais aconselhável que uma função retorne algo do que realiza a operação na função e depois não faça nada com isso

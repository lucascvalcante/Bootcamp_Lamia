def soma(a, b):  # função que recebe parâmetro a e b e retorna a soma deles
    return a + b


def sub(a, b):  # função que recebe parâmetro a e b e retorna a soma deles
    return a - b


somar = soma  # é possível armazenar uma função em uma variável
print(somar(3, 4))


# é possível criar uma função que receba como parâmetro uma outra função
def operacao_aritmetica(fn, op1, op2):
    # seu retorno vai ser a operação realizada com os 2 numeros que foram passados como parâmetros
    return fn(op1, op2)


# resultado vai armazenar o retorno da função, que recebe a função de 'soma' e os dois números que serão somados
resultado = operacao_aritmetica(soma, 13, 48)
print(resultado)

# nesse caso, recebe a função que subtrai os dois números
resultado = operacao_aritmetica(sub, 13, 48)
print(resultado)


def soma_parcial(a):  # define-se uma outra função dentro do corpo de outra função, assim, o retorno da função 'soma_parcial' é a função que está dentro dela
    def concluir_soma(b):
        return a + b
    return concluir_soma


# resultado final recebe o resultado da soma parcial, que passa 10 como parâmetro. Como a função retorna outra função, é possível colocar outro parâmetro junto na chamada
resultado_final = soma_parcial(10)(12)
print(resultado_final)

# dividir os processamentos em parciais é bom para otimizar o código, para que não seja necessário executar o mesmo bloco de código várias vezes de forma desnecessária

soma_1 = soma_parcial(1)
r1 = soma_1(2)
r2 = soma_1(3)
r3 = soma_1(4)

print(resultado_final, r1, r2, r3)

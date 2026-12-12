#define uma variável
a = 3
b = 4.4

#imprime o somatório das variáveis
print(a+b)

texto = 'Sua idade é...'
idade = 23

#faz a concatenação da string com o int, e converte o int em string, mas não é uma boa prática
#print(texto + str(idade))
print(f'{texto} {idade}') #imprime valor da variável

#imprime um bom dia 3x com a operação de multiplicação
print(3 * 'Bom dia ')
oi = 'Oi '
#imprime oi 3x
print(3 * oi)

#Em python não tem constantes, então é convenção colocar em letra maiúscula
PI = 3.14
#pega um valor fornecido pelo usuário
raio = float(input('Informe o raio da circunferência'))
area = PI * pow(raio, 2)

#imprime o raio
print(f'A área da circunferência é: {area} m2')

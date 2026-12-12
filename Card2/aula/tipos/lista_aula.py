nums = [1, 2, 3]  # cria uma lista
print(type(nums))  # imprime o tipo da variável(lista)

# adiciona um elemento na lista
nums.append(3)
print(len(nums))  # imprime o tamanho da lista
nums.append(100)
nums.append(2)
nums.append(3)
print(len(nums))


nums[3] = 100  # faz uma alteração no índice 3 da lista
print(nums)  # printa os elementos da lista
nums.insert(0, -200)  # coloca no índice 0 o -200 e descola os outros valores
print(nums)

# printa o elemento no índice 5 no vetor
print(nums[5])
print(nums[-2])  # imprime o valor na antepenúltima posição

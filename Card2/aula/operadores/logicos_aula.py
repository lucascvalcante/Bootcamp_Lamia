b1 = True
b2 = False
b3 = True

print(b1 and b2 and b3) #só será verdadeiro se todos forem verdadeiros
print(b1 or b2 or b3) #será verdadeiro se 1 for verdadeiro
print(b1 != b2) #se forem diferentes, é uma 'xor'
print(not b1) #nega b1, vira false
print(not b2) #nega b2, vira true

print(b1 and not b2 and b3)

x = 3
y = 4

print(b1 and not b2 and x < y) #é possível juntar operadores logicos com relacionais
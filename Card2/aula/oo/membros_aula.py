class Contador:
    contador = 0 # atributo de classe, um membro

    # nesse caso, não é possível acessar diretamente pela classe, é preciso de uma instância
    def inst(self):
        return 'Estou bem'

    # passa a ser um método de classe
    @classmethod
    def inc(cls): # recebe uma classe como parâmetro
        cls.contador += 1
        return cls.contador

    @classmethod
    def dec(cls):
        cls.contador -= 1
        return cls.contador

    # métodos static são usados quandod não é preciso acessar nada que pertence a classe
    @staticmethod
    def mais_um(n):
        return n + 1

    
# quando tenho um método de classe, não preciso criar uma instância

# não é necessário criar essa instância
c1 = Contador()
print(c1.inst())
# é possível apenas acessar diretamente
print(Contador.inc())
print(Contador.inc())
print(Contador.inc())
print(Contador.mais_um(99))

# print(c1.inc())
# print(c1.inc())
# print(c1.inc())
# print(c1.inc())

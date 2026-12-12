# Classe produto, com atributos (nome, preço e desconto) e métodos
class Produto:
    # função especial que instanciar um novo objeto, como um 'construtor' em poo
    def __init__(self, nome, preco=1.99, desc=0):
        self.__nome = nome  # atribui o nome passado como atributo no objeto
        self.__preco = preco # coloca 2 underlines = torna o atributo privado
        self.__desc = desc


    # funciona como se fosse um 'getter', retorna o nome do objeto que tem o atributo como privado
    @property 
    def nome(self): 
        return self.__nome # retorna o atributo 'nome' do objeto, que é privado


    @property
    def preco(self):
        return self.__preco


    @property
    def desc(self):
        return self.__desc


    # é um setter, define um novo nome para o objeto
    @nome.setter
    def nome(self, nome):
        self.__nome = nome


    @preco.setter
    def preco(self, preco):
        if preco > 0:
            self.__preco = preco


    @desc.setter
    def desc(self, desc):
        if desc > 0:
            self.__desc = desc


    # o @property faz com que seja possível acessar essa função como se fosse um atributo, é chamado de 'decorator'
    @property
    def preco_final(self):  # nao é necessário passar nenhum atributo além do próprio objeto da instância, já que a partir dele é possível acessar todos os seus atributos
        return self.preco * (1 - self.desc)  # retorna o produto com desconto


# forma de instanciar um produto
p1 = Produto('Caneta', 10, 0.1)
p2 = Produto('Caderno', 14, 0.5)


# forma de acessar o atributo dentro de uma classe, p1.nome = atributo nome do objeto
print(p1.nome, p1.preco, p1.desc, p1.preco_final)
print(p2.nome, p2.preco, p2.desc, p2.preco_final)
p1.preco = 15 # altera o valor do preço de p1 para 15
print(p1.nome, p1.preco, p1.desc, p1.preco_final)
p2.preco = 10
print(p2.nome, p2.preco, p2.desc, p2.preco_final)


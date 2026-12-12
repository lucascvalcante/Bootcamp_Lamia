class Carro:
    def __init__(self): # cria o construtor da classe carro e seta a velocidade em 0
        self.__velocidade = 0


    # 'getter' da velocidade
    @property
    def velocidade(self):
        return self.__velocidade


    def acelerar(self): # função de acelerar, adiciona sempre 5 no atributo 'velocidade' e retorna
        self.__velocidade += 5
        return self.__velocidade


    def frear(self): # faz o inverso do acelerar, subtrai 5 do atributo velocidade
        self.__velocidade -= 5
        return self.__velocidade


# uno recebe carro como classe pai, e não tem nenhum atributo ou método novo, ele herda tudo da classe pai
class Uno(Carro): 
    pass


class Ferrari(Carro):
    def acelerar(self):
        super().acelerar() # utiliza o método acelerar da classe pai através do 'super'
        return super().acelerar() # acelera duas vezes


# cria um objeto carro 
c1 = Carro()
c2 = Uno() # é possível criar um carro como 'uno'
c3 = Ferrari()

# acelera e imprime sua velocidade atual
print(c1.acelerar()) 
print(c2.acelerar())
print(c3.acelerar())
# frea e imprime
print(c1.frear())



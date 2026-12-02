# Declaração de Classe
class Gafanhoto:
    def __init__(self): # * Método Construtor
        # Atributos de Instância
        self.name = ""
        self.age = 0

    # Métodos de Instância
    def birthday(self):
        self.age = self.age + 1

    def message(self):
        return f"O {self.name} é Gafanhoto(a) e tem {self.age} anos de idade!"

# Declaração de Objeto
g1 = Gafanhoto()
g1.name = str(input("Digite seu nome: "))
g1.age = int(input("Digite sua idade: "))
g1.birthday()
print(g1.message())
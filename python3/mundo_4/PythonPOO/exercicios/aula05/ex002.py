# Declaração de Classe
class Gafanhoto:
    """
    Essa classe cria um Gafanhoto, que é uma pessoa que tem nome e idade.
    Para criar uma nova pessoa, use:
    variavel = Gafanhoto(nome, idade)
    """
    def __init__(self, name="Vazio", age=0): # * Método Construtor
        # Atributos de Instância
        self.name = name
        self.age = age

    # Métodos de Instância
    def birthday(self):
        self.age = self.age + 1

    def __str__(self): # Dunder Method
        return f"O {self.name} é Gafanhoto(a) e tem {self.age} anos de idade!"
    
    def __getstate__(self):
        return f"Estado: nome = {self.name}; idade = {self.age}"

# Declaração de Objeto
g1 = Gafanhoto(
    str(input("Nome: ")),
    int(input("Idade: "))
)
print(g1.__dict__) # Attribut
print(g1.__getstate__()) # Method
print(g1.__doc__) # Dunder Attribut
print(g1.__class__) # Dunder Attribut para saber a classe de um objeto
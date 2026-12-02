from rich import print
from rich import inspect
#|> Declarando a Classe
class Functionary:
    """
    Registra o nome, setor e cargo de um funcionário e mostra na tela uma apresentação a dele(a). 
    """
    #* Atributo de Classe
    enterprise = "Senai"
    def __init__(self, name, sector, position):
        ## Atributos de Instância.
        self.name = name
        self.department = sector
        self.post = position
    #? Métodos de Instância
    def presentation(self) -> str:
        return f":wave: Olá, sou [bold blue]{self.name}[/] e sou {self.post} do setor de {self.department} da empresa {self.__class__.enterprise}."
#|> Declarando os Objetos
f1 = Functionary("Alanclei", "TI", "Analista")
print(f1.presentation())
f2 = Functionary("Ana", "Administração", "Assitente de Rh")
print(f2.presentation())

inspect(Functionary)

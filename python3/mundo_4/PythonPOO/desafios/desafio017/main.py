from rich import print, inspect
from rich.panel import Panel 
#|> Declaração de Classe
class Product:
    """
    Cadastra um produto com nome e preço.
    Returns:
        Um painel com o nome do produto e o preço centralizados em forma de etiqueta
    """
    #=> Método Construtor
    def __init__(self, name, price):
        #* Atributos de Instância
        self.name = name
        self.price = price
    #=> Método de Instância
    def label(self) -> Panel:
        panel = Panel(f"{self.name.center(35)}\n{"-"*35}\n{f"R$ {self.price:,.2f}":.^35}", title=":label: [bold green]Etiqueta[/]", style="bold white", width=39)
        return panel
#|> Declaração de Objetos
p1 = Product("Notebook Lenovo", 3_500.00)
p2 = Product("Cadeira Egornômica", 2_399.99)
print(p1.label())
print(p2.label())

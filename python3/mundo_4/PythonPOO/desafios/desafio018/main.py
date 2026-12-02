from rich import print, inspect
from rich.panel import Panel
#|> Declaração de Classe
class Barbecue:
    """
    Recebe a quantidade de pessoas que vai participar de um churrasco. Como padrão o calculo é feito: cada pessoa vai comer 400g e o valor da carne é de 82.40Kg. 
    Returns:
        Um painel com a quantidade de integrantes o total de gramas que cada um vai comer com o valor do quilo de 82.40kg, vai recomendar um total de kilo de carne que vai ser comprada
    """
    #* Atributos de Classe
    standard_consum: float = 0.400 ## Cada pessoa vai comer por padrão 400g de carne
    price_kg: float = 82.40 ## Preço médio do quilo da carne. 
    #=> Método Construtor
    def __init__(self, title, peoples):
        #* Atributos de Instância
        self.title = title
        self.peoples = peoples
    #=> Método de Instância
    # Calculando o total de quilos.
    def total_kg(self) -> float:
        return self.peoples * Barbecue.standard_consum
    # Calculando o valor total.
    def value_total(self) -> float:
        return Barbecue.price_kg * self.total_kg()
    # Dividindo o valor para cada integrante
    def value_div(self) -> float:
        return self.value_total() / self.peoples
    # Mostrando a analise dos calculos e apresenta as informações da classe Barbecue.
    def analisys(self) -> Panel:
        #>>> Mensagem
        panel = Panel(f"Analise do [bold green]{self.title}[/] com [bold blue]{self.peoples} convidados[/]\nCada convidado vai comer {Barbecue.standard_consum}Kg de carne e cada quilo custa R$ {Barbecue.price_kg:,.2f}.\nRecomendável comprar [bold blue]{self.total_kg():,.3f}Kg[/] de carne.\nO custo total sera de [bold green]R$ {self.value_total():,.2f}[/].\nCada convidado pagará [bold yellow]R$ {self.value_div():,.2f}[/] para participar do churras.", title=f"[bold green]{self.title}[/]", style="bold white", width=80)
        return panel
#|> Declaração de Objeto
p1 = Barbecue("Bonde do Churras", 2)
print(p1.analisys())

p2 = Barbecue("Churras do Fim de Ano", 100)
print(p2.analisys())
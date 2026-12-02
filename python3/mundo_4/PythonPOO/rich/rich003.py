from rich import print
from rich.table import Table

table = Table(title="Tabela de preços")

table.add_column("[bold white]Produto[/]", justify="right",style="bold white")
table.add_column("[bold white]Valor[/]", justify="center", style="bold green")
table.add_row("Mouse", "R$50,00")
table.add_row("Teclado", "R$200,00")

print(table)
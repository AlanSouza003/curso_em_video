from rich import print
from time import sleep

#|> Declaração da Classe
class Book:

    #=> Método de Construtor
    def __init__(self, title, tot_page):
        self.title = title
        self.tot_page = tot_page
        self.pag_actual = 1
        print(f':book: [bold white]Livro [bold green]"{self.title}"[/] aberto e contém [bold orange3]{self.tot_page} páginas[/]. Você está na [bold orange3]página {self.pag_actual}[/].')

    #=> Método de Instância
    def advance(self, page) -> int:
        count_page = 0
        for ap in range(0, page, 1):
            if not self.end_book():
                self.pag_actual += 1
                print(f"[bold white]Pág{self.pag_actual}[/] :play_button: ", end='')
                sleep(0.3)
                count_page += 1 
        print(f"[bold blue]Você avançou {count_page} páginas, e está na [bold orange3]página {self.pag_actual}[/].[/]")
        if self.end_book():
            print(f':police_car_light: [bold yellow]Você chegou ao fim do livro [bold green]"{self.title}"[/]![/]')

    def end_book(self) -> bool:
        return True if self.pag_actual == self.tot_page else False

#|> Declaração de Objetos
b1 = Book("Fides Et Ratio", 20)
b1.advance(5)
b1.advance(10)
b1.advance(50)
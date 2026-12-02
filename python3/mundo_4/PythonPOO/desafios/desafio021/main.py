from rich import print


# |> Declarando uma Classe
class Pen:
    # => Método de Construção
    def __init__(self, color):
        ## Atributos de Instância
        match color.lower().strip():
            case "azul":
                choice = "[bold blue]"
            case "vermelho" | "vermelha":
                choice = "[bold red1]"
            case "verde":
                choice = "[bold green]"
            case _:
                choice = "[bold white]"
        self.name_color = color
        self.color = choice
        self.tocover = True

    # => Métodos de Instância
    def cover(self):
        self.tocover = True

    def uncover(self):
        self.tocover = False

    def linebreak(self, qtd=1):
        print("\n" * qtd)

    def write(self, txt):
        if self.tocover:
            print(
                f":police_car_light: [bold white]A caneta {self.color}{self.name_color.upper()}[/] está tampada![/]"
            )
        else:
            print(f"{self.color}{txt}[/]", end=" ")


# |> Declaração dos Objetos
c1 = Pen("verde")
c2 = Pen("vermelha")
c3 = Pen("azul")

c1.uncover()

c3.uncover()

c1.write("Olá, pesssoal!")
c1.cover()
c2.write("Sejam bem-vidos,")
c2.cover()
c3.write("ao meu mundo pyhton!")
c3.cover()
print()

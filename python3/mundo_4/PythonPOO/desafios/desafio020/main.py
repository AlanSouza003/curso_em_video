from rich import print
from rich.panel import Panel

#|> Declarando a Classe
class Gamer:
    #=> Método Construtor
    def __init__(self, name, nick):
        ## Atributos de Instância
        self.name = name
        self.nickname = nick
        self.favorite = []
    #=> Método de Instância
    def add_game(self, games):
        self.favorite.append(games)
        self.favorite = sorted(self.favorite, key=str.lower) 
    def record(self):
        list_games = f":video_game: {"\n:video_game: ".join(self.favorite)}"
        box = Panel(f"Nome real: [bold gray3 on blue]{self.name}[/]\nJogos Favoritos:\n[bold blue]{list_games}[/]", title=f'[bold white]Player <[bold green]{self.nickname}[/]>', style='bold white', width=35)
        print(box)

#|> Declarando o Objeto
g1 = Gamer("Alan Souza", "AlanKillerWp")

g1.add_game("GTA VI")
g1.add_game("God Of War")
g1.add_game("Clash Royale")
g1.add_game("Fortnite")

g1.record()

g2 = Gamer("Isabelle", "Isa123")

g2.add_game("Roblox")
g2.add_game("Mario Bros.")

g2.record()
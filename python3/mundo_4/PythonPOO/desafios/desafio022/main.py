from rich import print
from rich.panel import Panel

#|> Declarando Classe
class RemoteControl:
    #* Atributos de Classe
    channel_min:int = 1
    channel_max:int = 16
    volume_min:int = 1
    volume_max:int = 20
    #=> Método de Construção
    def __init__(self, channel = 1, volume = 5):
        #* Atributos de Instância
        self.channel_current:int = channel
        self.volume_current:int = volume
        self.connected:bool = False
    #=> Métodos de Instância
    def on_off(self):
        self.connected = not self.connected
    def forward_channel(self):
        if self.connected:
            if self.channel_current == RemoteControl.channel_max:
                self.channel_current = RemoteControl.channel_min
            else:
                self.channel_current += 1
    def back_channel(self):
        if self.connected:
            if self.channel_current == RemoteControl.channel_min:
                self.channel_current = RemoteControl.channel_max
            else:
                self.channel_current -= 1
    def volume_plus(self):
        if self.connected:
            if self.volume_current != RemoteControl.volume_max:
                self.volume_current += 1
    def volume_less(self):
        if self.connected:
            if self.volume_current != RemoteControl.volume_min:
                self.volume_current -= 1
    def view_tv(self):
        content = ''
        if not self.connected:
            content = f":no_entry_sign: [bold red1]A Tv está desligada[/]"
        else:
            content = f"CANAL  = "
            for channel in range(RemoteControl.channel_min, RemoteControl.channel_max + 1):
                if channel == self.channel_current:
                    content += f"[gray3 on yellow] {channel} [/] "
                else:
                    content += f"{channel} "
            content += f"─" * 51
            content += f"\nVOLUME = "
            for volume in range(RemoteControl.volume_min, RemoteControl.volume_max + 1):
                if volume <= self.volume_current:
                    content += f"[on blue] [/] "
                else: 
                    content += f"[on gray11] [/] "
        tv = Panel(content, title="[bold white][ [bold green]TV[/] ][/]", width=55, style="bold white")
        print(tv)

#|> Declarando Objetos
tv = RemoteControl()
while True:
    tv.view_tv()
    control = input(f"< CH{tv.channel_current} >    - VOL{tv.volume_current} + ")
    match control:
        case "0":
            break
        case "@":
            tv.on_off()
        case ">":
            tv.forward_channel()
        case "<":
            tv.back_channel()
        case "+":
            tv.volume_plus()
        case "-":
            tv.volume_less()
    print("\n"*10)
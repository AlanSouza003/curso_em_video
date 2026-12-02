from rich import print
from rich import inspect

# Declaração de Classe
class bankAccount:
    """
    Cria uma conta bancária e permite fazer saques e depósitos.
    """
    def __init__(self, id, name, balance=0): # * Método Construtor
        # Atributos de Instância
        self.id = id
        self.holder = name
        self.balance = balance
        print(f"\033[1;92mConta {self.id} criada com sucesso! " 
              f"Saldo atual de R${self.balance:,.2f}\033[0m")
    # Métodos de Instância
    def __str__(self):
        return (f"\033[1;97mA conta {self.id} de {self.holder} tem "
                f"R${self.balance:,.2f} de saldo!\033[0m")

    def sake(self, value):
        if value <= self.balance:
            self.balance -= value
            print(f"\033[1;97mSaque de\033[0m "
                f"\033[1;91m-R${value:,.2f}\033[0m \033[1;97mrealizado" 
                f"na conta {self.id}\033[0m")
        else:
            print(f"\033[1;91mSaque NEGADO de R${value:,.2f} na conta {self.id}: "
                  f"SALDO INSUFICIENTE\033[0m")

    def deposit(self, value):
        self.balance += value
        print(f"\033[1;97mDepósito de\033[0m "
              f"\033[1;92m+R${value:,.2f}\033[0m \033[1;97mautorizado "
              f"na conta {self.id}\033[0m")

# Declaração de Objetos
account1 = bankAccount(122, "Alanclei", 10000)
account1.deposit(500)
account1.sake(20000)
inspect(account1)
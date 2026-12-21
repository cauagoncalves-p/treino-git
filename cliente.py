class Cliente:
    def __init__(self, nome):
        self.nome = nome

    def cadastrar(self):
        print(f"Cliente {self.nome} cadastrado!")
        
    def saudacao(self):
        print(f"Olá, eu sou o {self.nome}")
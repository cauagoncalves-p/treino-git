class Cliente:
    def __init__(self, nome, email, telefone):
        self.nome = nome
        self.email = email
        self.telefone = telefone

    def cadastrar(self):
        print(f"Cliente {self.nome} cadastrado!")
        
    def saudacao(self):
        print(f"Olá, eu sou o {self.nome}")
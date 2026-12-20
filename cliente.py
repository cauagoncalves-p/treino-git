class Cliente:
    def __init__(self, nome):
        self.nome = nome

    def cadastrar(self):
        print(f"Cliente {self.nome} cadastrado!")
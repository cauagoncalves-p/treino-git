class Cliente:
    def __init__(self, nome, email, telefone):
        self.nome = nome
        self.email = email
        self.telefone = telefone

    def cadastrar(self):
        print(f"""Cliente {self.nome} cadastrado!
              Dados Cadastrados: \n email: {self.email}\n telefone:{self.telefone}
              """)
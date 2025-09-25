def cadastro():
    nome = input("Digite seu nome:")
    cpf = input("Digite CPF:")
    endereco = input("Digite seu endereço: ")
    idade = input("Digite sua idade")
    
    
    if idade < 18:
        print("Voce é menor de idade caí fora")
    else:
        print("Cadrastro concluido com sucesso.")
        print("Meu nome é: ", nome)
        print("Meu cpf é: ", cpf)
        print("Meu endereco é: ", endereco)
cadastro()

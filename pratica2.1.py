def cadrastro():
    nome = input("Digite o seu nome: ")
    cpf = input("Digite o seu CPF: ")
    endereco = input("Digite o seu endereço: ")
    idade = int(input("Digite sua idade: "))
    if idade < 18:
        print("Você é menor de idade não pode se cadrastrar.")
    else:
        print("Cadrastro concluido com sucesso.")
        print("Meu nome é: ", nome)
        print("Meu cpf é: ", cpf)
        print("Meu endereco é: ", endereco)
    
    
cadrastro()
    
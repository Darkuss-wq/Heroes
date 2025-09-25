def cadastro():
    #ver =  verificação
    ver = int(input("""---Seja Bem vindo a escola Professor Onelio Porto, escolha como gostaria de seguir adiante---\n1-Professor \n2-Gestor \n3-Aluno \n: """))

   #Essa é a parte de acesso ou cadastro do professor:
    if ver == 1:
            login = input("É o seu primeiro acesso? 1-Para sim e 2-Para não\n:")
            if login == 1:
                cadastrar = input("Digite seu nome completo: ")
                idd = float(input("Digite sua idade em formato em dia, mês e ano de nascimento: "))
                Faculdade = input("Escreva em qual faculdade você se formou: ")
                enviar = print("\nEnviaremos seus dados para fazer um pré-cadastro. Entraremos em contato caso haja interesse no seu curriculo." )
            elif login == 2:
                nome = input("Digite o seu nome: ")
                cpf = input("Digite o seu cpf: ")
    #Dentro da parte de professor tem a formação.  
                formacao = int(input("\nIndique qual é o seu nivel de formação para descobrir qual sera aproximadamente o seu salario->1 \nDigite 1 para graduado. \nDigite 2 para mestre. \nDigite 3 para doutor: "))
          
                if formacao == 1:
                    sl = 1596 + (2000)
                print("O seu salario será de {}".format(sl))
            elif formacao == 2:
                sl = 1596 + (3000)                
                print("O seu salario será de {}".format(sl))    
            elif formacao == 3:
                sl = 1596 + (4000)
                print("O seu salario será de {}".format(sl))
            print("{} o seu cadastro foi concluido perfeitamente o seu cpf é {}!".format(nome, cpf))
    elif ver == 2:
            nome = input("Digite o seu nome: ")
            cpf = input("Digite o seu cpf")
            print("Cadrastro concluido {}! O seu ID será {} ".format(nome, cpf))
    elif ver == 3:
            nome = input("Digite o nome: ")
            cpf = input("Digite o cpf: ")
            mat = input("Digite a matricula:")
            idade = input("Digite a idade do aluno: ")
            serie = input("Digite a serie do aluno")
            print("O aluno {} de cpf {} e matricula {} foi cadastrado na serie {} aos {} anos".format(nome, cpf, mat, serie, idade))
    else:
        print("Indentificação errada")
def media():
    nomeA = input("Digite o nome do aluno para ser avaliado: ")
    nota1 = float("Digite a primeira nota do aluno: ")
    nota2 = float("Digite a segunda nota do aluno: ")
    nota3 = float("Digite a terceira nota do aluno: ")
    media = (nota1 + nota2 + nota3) / 3
    if media <= 7:
        print("O aluno {} teve a media {} com a nota do primeiro bimestre sendo {} a nota do segundo bimestre sendo {} e a nota do terceiro bimestre {}. E ele está aprovado!".format(nomeA, media, nota1, nota2, nota3))
    elif media < 6:
        print("O aluno {} teve a media {} com a nota do primeiro bimestre sendo {} a nota do segundo bimestre sendo {} e a nota do terceiro bimestre {}. E ele está reprovado!".format(nomeA, media, nota1, nota2, nota3))
    elif media > 6 and media < 7:
        print("O aluno {} teve a media {} com a nota do primeiro bimestre sendo {} a nota do segundo bimestre sendo {} e a nota do terceiro bimestre {}. E ele está de recuperação!".format(nomeA, media, nota1, nota2, nota3))
def alugar():
    #oa = Objeto a ser alugado
    print("Faça o seu cadastro")
    ver = int(input("1 - Professor\n 2-Gestor \n 3- Aluno:\n "))
    if ver == 1:
            nome = input("Digite o seu nome: ")
            cpf = input("Digite o seu cpf")
            ng = int(input("Digite 1 para graduado\n2 para mestre\n 3 para doutor"))
            if ng == 1:
                sl = 1596 + (2000)
                print("O seu salario será de {}".format(sl))
            elif ng == 2:
                sl = 1596 + (3000)                
                print("O seu salario será de {}".format(sl))    
            elif ng == 3:
                sl = 1596 + (4000)
                print("O seu salario será de {}".format(sl))
            print("{} o seu cadastro foi concluido perfeitamente o seu cpf é {}!".format(nome, cpf))
            cargo = 1
    elif ver == 2:
            nome = input("Digite o seu nome: ")
            cpf = input("Digite o seu cpf")
            print("Cadrastro concluido {}! O seu ID será {} ".format(nome, cpf))
            cargo = 1
    elif ver == 3:
            nome = input("Digite o nome: ")
            cpf = input("Digite o cpf: ")
            mat = input("Digite a matricula:")
            idade = input("Digite a idade do aluno: ")
            serie = input("Digite a serie do aluno")
            print("O aluno {} de cpf {} e matricula {} foi cadastrado na serie {} aos {} anos".format(nome, cpf, mat, serie, idade))
            cargo = 0
    oa = int(input("Digite o que você quer alugar\n 1 - para projetor 2 - para livros 3 - para sala"))
    if oa == 1 and cargo == 1:
        a = input("Existem 3 projetores disponiveis, deseja alugar?")
        if a == 1:
            print("Existem 2 projetores disponiveis para alugar.")
        elif a == 2:
            print("Volte sempre!")
    elif oa == 2:
        livros = ["A culpa é das estrelas", "Frankstein", "Orgulho e preconceito", "Diario das princesas", "Hopeless"]
        print("Os livros disponiveis são {}".format(livros))
        op = input("Digite 1 para alugar {} 2 para alugar {} 3 para alugar {} 4 para {} 5 {}".format(livros(0),livros(1),livros(2),livros(3),livros(4)))
        print(op)
    elif oa == 3:
        print("")
cadastro()
alugar()
media()


import subprocess
print("-"*60)
print("SISTEMA DE PRODUTOS")
print("-"*60)
    
while True:

    print("-- Menu Principal --")
    print("1) Gerenciar Produtos (CRUD)")
    print("2) Relatórios")
    print("3) Resetar Base de Dados")
    print("0) Sair")
    print("-"*50)

    escolha = input(">> Digite aqui a opção: ")

    match escolha:
        case "1":
            subprocess.run(["python", "0 - Projeto\\crud.py"])

        case "2":
            subprocess.run(["python", "0 - Projeto\\relatorios.py"])

        case "3":
            senha = input("Digite a senha de administrador: ")

            if senha == "1234":
                subprocess.run(["python", "0 - Projeto\\dados.py"])
            else:
                print("!! Senha incorreta !!")

        case "0":
            break

        case _:
            print("!! Opção inválida !!")
    print("-"*50)
    input("Aperte ENTER para continuar...")
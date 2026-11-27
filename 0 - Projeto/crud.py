import pandas as pd
import defCrud

tabela = pd.read_csv("dados/produtos.csv")

while True:
    print("-"*60)
    print("1) Mostrar tabela 2) Salvar tabela")
    print("3) Inserir Registro 4) Deletar Registro 5) Consultar Personalizada")
    print("6) Alterar Produto (Indice) 7) Alterando Produto (pesquisa)")
    print("8) Deletar Registro (pesquisa) 0) Sair")
    print("-"*60)

    escolha = input("Digite aqui a opção: ")
    print("-"*60)

    match escolha:
        case "1":
            defCrud.mostrar(tabela)

        case "2":
            defCrud.salvar(tabela)

        case "3":
            defCrud.inserir(tabela)

        case "4":
            tabela = defCrud.deletar(tabela)

        case "5":
            defCrud.consultar(tabela)

        case "6":
            defCrud.alterarIndice(tabela)

        case "7":
            defCrud.alterarPesquisa(tabela)

        case "8":
            tabela = defCrud.deletarPesquisa(tabela)

        case "0":
            break

    input("Aperte enter para continuar...")

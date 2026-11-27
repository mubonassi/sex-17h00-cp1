import pandas as pd
import defRelatorio

tabela = pd.read_csv("dados/produtos.csv")

while True:
    print("-- Relatório Geral --")
    print("1) Gráfico de Barras; 2) Gráfico de Linhas 3) Gráfico de Pizza 4) Group By")
    print("-- Relatório Especifico --")
    print("1.5) Gráfico de Barras 2.5) Gráfico de Linhas 3.5) Gráfico de Pizza")
    print("-- Gráfico com Group By --")
    print("4.1) Gráfico de Barras 4.2) Gráfico de Linhas 4.3) Gráfico de Pizza ")
    print("0) Sair")

    escolha = input(">> Digite aqui a opção: ")

    match escolha:
        case "1":
            defRelatorio.grafBarra(tabela)

        case "1.5":
            pesquisa = defRelatorio.filtrar(tabela)
            if pesquisa is not False:
                defRelatorio.grafBarra(pesquisa)

        case "2":
            defRelatorio.grafLinhas(tabela)

        case "2.5":
            pesquisa = defRelatorio.filtrar(tabela)
            if pesquisa is not False:
                defRelatorio.grafLinhas(pesquisa)

        case "3":
            defRelatorio.grafPizza(tabela)

        case "3.5":
            pesquisa = defRelatorio.filtrar(tabela)
            if pesquisa is not False:
                defRelatorio.grafPizza(pesquisa)

        case "4":
            relatorio = defRelatorio.agrupar(tabela)
            if relatorio is not False:
                print(relatorio)

        case "4.1":
            relatorio = defRelatorio.agrupar(tabela)
            if relatorio is not False:
                defRelatorio.grafBarra(relatorio, True)

        case "4.2":
            relatorio = defRelatorio.agrupar(tabela)
            if relatorio is not False:
                defRelatorio.grafLinhas(relatorio, True)

        case "4.3":
            relatorio = defRelatorio.agrupar(tabela)
            if relatorio is not False:
                defRelatorio.grafPizza(relatorio, True)

        case "0":
            break

        case _:
            print("ERRO: Escolha uma opção correta!")

    input("Aperte enter para continuar...")

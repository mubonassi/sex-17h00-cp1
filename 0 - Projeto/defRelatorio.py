
import pandas as pd
import matplotlib.pyplot as plt


def grafPizza(tabela, agrupado=False):
    cores = ["purple","pink","red","orange","yellow"]

    if agrupado:
        x = tabela.index
        y = tabela.values
        campo = tabela.name
    else:
        campo = input("> Digite o nome do campo para realizar o relatório: ")
        if campo in ["Quantidade","Valor"]:
            x = tabela["Produto"]
            y = tabela[campo]
        else:
            return

    maiorValor = y.max()
    destaques = []

    for prod in y:
        if prod == maiorValor:
            destaques.append(0.2)
        else:
            destaques.append(0)

    plt.pie(y,labels=x,colors=cores,explode=destaques)
    plt.title(f"{campo} dos Produtos")

    plt.show()


def grafLinhas(tabela, agrupado=False):
    if agrupado:
        x = tabela.index
        y = tabela.values
        campo = tabela.name
    else:
        campo = input("> Digite o nome do campo para realizar o relatório: ")
        if campo in ["Quantidade","Valor"]:
            x = tabela["Produto"]
            y = tabela[campo]
        else:
            return

    plt.plot(x, y, color="pink",linewidth=3,linestyle="-",marker="*", markersize=15,markerfacecolor="red",markeredgecolor="pink")
    plt.title(f"{campo} dos Produtos")
    plt.xlabel("Registros")
    plt.ylabel(campo)
    plt.xticks(rotation=90)

    plt.tight_layout()

    plt.show()


def grafBarra(tabela, agrupado=False):
    if agrupado:
        x = tabela.index
        y = tabela.values
        campo = tabela.name
    else:
        campo = input("> Digite o nome do campo para realizar o relatório: ")
        if campo in ["Quantidade","Valor"]:
            x = tabela["Produto"]
            y = tabela[campo]
        else:
            return

    plt.figure(figsize=(12,6))
    relatorio = plt.bar(x,y,color="purple",width=0.5,edgecolor="black",linewidth=2)

    plt.grid(True)
    plt.grid(axis="y",color="red",linestyle="-")
    plt.grid(axis="x",linestyle="none")

    plt.title(f"{campo} de Produtos")
    plt.xlabel("Produtos")
    plt.ylabel(campo)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.bar_label(relatorio, padding=3)

    plt.show()


def filtrar(tabela):
    try:
        filtro = input("> Digite se a pesquisa será de valor maior '>' ou menor '<': ")
        campo = input("> Digite qual o campo para realizar a pesquisa: ")
        valor = int(input("> Digite o valor da pesquisa: "))

        if filtro in [">","<"] and campo in ["Quantidade","Valor"] and valor > 0:
            if filtro == ">":
                pesquisa = tabela[tabela[campo] >= valor]
            else:
                pesquisa = tabela[tabela[campo] <= valor]
            return pesquisa
        else:
            print("ERRO: Não sei o que, mas conserta aí. Boa sorte.")
            return False
    except:
        print("ERRO: Algo cabuloso. Não sei. Mas impedi de dar zika.")
        return False


def agrupar(tabela):
    escolha = input("> Digite se deseja por 'soma' (de quantidade) ou por 'média' (preço): ")

    if escolha == 'soma':
        relatorio = tabela.groupby("Categoria")["Quantidade"].sum()
    elif escolha == 'média':
        relatorio = tabela.groupby("Categoria")["Valor"].mean()
    else:
        print("Escolha uma das opções corretas!")
        return False

    return relatorio


def mostrar(tabela):
    print(tabela)


def salvar(tabela):
    tabela.to_csv("dados/produtos.csv", index=False)
    tabela.to_excel("dados/produtos.xlsx", index=False)
    print("-- Salvo com Sucesso --")


def inserir(tabela):
    produto = input("Digite o nome do produto: ")
    categoria = input("Digite o nome da categoria: ")
    quantidade = int(input("Digite a quantidade no estoque: "))
    valor = float(input("Digite o valor do produto: "))

    tabela.loc[len(tabela)] = [produto, categoria, quantidade, valor]
    print("-- Inserido com Sucesso --")


def deletar(tabela):
    indice = int(input("Digite o indice do item que deseja deletar: "))
    tabela = tabela.drop(indice).reset_index(drop=True)
    print("-- Deletado com Sucesso --")
    return tabela


def consultar(tabela):
    campo = input("Digite aqui o campo para realizar a pesquisa: ")
    valor = input("Digite aqui o valor para realizar a pesquisa: ")

    if campo in ["Produto", "Categoria", "Quantidade", "Valor"]:
        if campo in ["Quantidade", "Valor"]:
            valor = float(valor)

        item = tabela[tabela[campo] == valor]
        print(item)


def alterarIndice(tabela):
    indice = int(input("Digite o indice do produto: "))
    campo = input("Digite qual campo deseja alterar do produto: ")
    valor = input("Digite qual valor a se alterar: ")

    if campo in ["Produto", "Categoria", "Quantidade", "Valor"]:
        if campo == "Quantidade":
            valor = int(valor)
        elif campo == "Valor":
            valor = float(valor)

        tabela.loc[indice, campo] = valor
        print("-- Alterado com Sucesso --")
    else:
        print("!! Campo não encontrado !!")


def alterarPesquisa(tabela):
    campo = input("Digite qual o campo deseja alterar do produto: ")
    valor = input("Digite o valor do campo que deseja alterar: ")
    valorNovo = input("Digite qual valor a se alterar: ")

    if campo in ["Produto", "Categoria", "Quantidade", "Valor"]:
        if campo == "Quantidade":
            valor = int(valor)
            valorNovo = int(valorNovo)
        elif campo == "Valor":
            valor = float(valor)
            valorNovo = float(valorNovo)

        tabela.loc[tabela[campo] == valor, campo] = valorNovo
    else:
        print("!! Campo não Encontrado !!")


def deletarPesquisa(tabela):
    campo = input("Digite aqui o campo para realizar a pesquisa: ")
    valor = input("Digite aqui o valor para realizar a pesquisa: ")

    if campo in ["Produto", "Categoria", "Quantidade", "Valor"]:
        if campo in ["Quantidade", "Valor"]:
            valor = float(valor)

        tabela = tabela.drop(
            tabela[tabela[campo] == valor].index
        ).reset_index(drop=True)

    return tabela

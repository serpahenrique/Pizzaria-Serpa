import rich.console
import rich.table
import rich.prompt

import conexao_banco

console = rich.console.Console()


def pesquisa_avancada_pizzas():
    console.print("\n--- PESQUISA AVANCADA DE PIZZAS ---")

    nome_pizza_pesquisada = rich.prompt.Prompt.ask("Digite parte do nome da pizza", default="")
    preco_minimo_pesquisado = rich.prompt.FloatPrompt.ask("Digite o preco minimo", default=0.0)
    preco_maximo_pesquisado = rich.prompt.FloatPrompt.ask("Digite o preco maximo", default=999999.0)

    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        SELECT pizza.id_pizza, pizza.nome_pizza, pizza.tamanho_pizza, pizza.preco_pizza,
        pizza.quantidade_vendida_pizza, categoria_pizza.nome_categoria_pizza
        FROM pizza
        INNER JOIN categoria_pizza ON pizza.id_categoria_pizza = categoria_pizza.id_categoria_pizza
        WHERE pizza.nome_pizza ILIKE %s
        AND pizza.preco_pizza BETWEEN %s AND %s
        ORDER BY pizza.id_pizza;
    """

    valor_nome_pesquisado = "%" + nome_pizza_pesquisada + "%"

    cursor.execute(comando, (valor_nome_pesquisado, preco_minimo_pesquisado, preco_maximo_pesquisado))
    lista_pizzas_encontradas = cursor.fetchall()

    cursor.close()
    conexao.close()

    tabela = rich.table.Table(title="Resultado da Pesquisa Avancada")
    tabela.add_column("ID")
    tabela.add_column("Nome")
    tabela.add_column("Tamanho")
    tabela.add_column("Preco")
    tabela.add_column("Quantidade Vendida")
    tabela.add_column("Categoria")

    for linha_pizza in lista_pizzas_encontradas:
        tabela.add_row(
            str(linha_pizza[0]),
            linha_pizza[1],
            linha_pizza[2],
            str(linha_pizza[3]),
            str(linha_pizza[4]),
            linha_pizza[5]
        )

    console.print(tabela)

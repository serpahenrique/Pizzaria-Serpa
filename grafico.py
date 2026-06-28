import plotly.express as grafico_plotly

import conexao_banco


def gerar_grafico_pizzas():
    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        SELECT categoria_pizza.nome_categoria_pizza, SUM(pizza.quantidade_vendida_pizza) AS quantidade_total_vendida
        FROM pizza
        INNER JOIN categoria_pizza ON pizza.id_categoria_pizza = categoria_pizza.id_categoria_pizza
        GROUP BY categoria_pizza.nome_categoria_pizza
        ORDER BY categoria_pizza.nome_categoria_pizza;
    """
    cursor.execute(comando)
    lista_dados_agrupados = cursor.fetchall()

    cursor.close()
    conexao.close()

    if not lista_dados_agrupados:
        print("Nao existem pizzas cadastradas para gerar o grafico.")
        return

    lista_nomes_categoria_pizza = [linha_dado[0] for linha_dado in lista_dados_agrupados]
    lista_quantidade_total_vendida = [linha_dado[1] for linha_dado in lista_dados_agrupados]

    figura_grafico = grafico_plotly.bar(
        x=lista_nomes_categoria_pizza,
        y=lista_quantidade_total_vendida,
        labels={"x": "Categoria", "y": "Quantidade Total Vendida"},
        title="Quantidade Total de Pizzas Vendidas por Categoria"
    )

    figura_grafico.show()

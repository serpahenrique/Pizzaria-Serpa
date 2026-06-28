import flask

import conexao_banco

aplicacao_web = flask.Flask(__name__)

MODELO_PAGINA_WEB = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Cardapio da Pizzaria</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        h1 { color: #333; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #cccccc; padding: 10px; text-align: left; }
        th { background-color: #c0392b; color: white; }
        tr:nth-child(even) { background-color: #f2f2f2; }
    </style>
</head>
<body>
    <h1>Cardapio de Pizzas</h1>
    <table>
        <tr>
            <th>ID</th>
            <th>Nome da Pizza</th>
            <th>Tamanho</th>
            <th>Preco</th>
            <th>Quantidade Vendida</th>
            <th>Categoria</th>
        </tr>
        {% for pizza in lista_pizzas %}
        <tr>
            <td>{{ pizza[0] }}</td>
            <td>{{ pizza[1] }}</td>
            <td>{{ pizza[2] }}</td>
            <td>{{ pizza[3] }}</td>
            <td>{{ pizza[4] }}</td>
            <td>{{ pizza[5] }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""


@aplicacao_web.route("/")
def pagina_inicial():
    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        SELECT pizza.id_pizza, pizza.nome_pizza, pizza.tamanho_pizza, pizza.preco_pizza,
               pizza.quantidade_vendida_pizza, categoria_pizza.nome_categoria_pizza
        FROM pizza
        INNER JOIN categoria_pizza ON pizza.id_categoria_pizza = categoria_pizza.id_categoria_pizza
        ORDER BY pizza.id_pizza;
    """
    cursor.execute(comando)
    lista_pizzas = cursor.fetchall()

    cursor.close()
    conexao.close()

    return flask.render_template_string(MODELO_PAGINA_WEB, lista_pizzas=lista_pizzas)


def iniciar_pagina_web():
    aplicacao_web.run(debug=True, port=5000)


if __name__ == "__main__":
    iniciar_pagina_web()

import csv
import rich.console
import rich.prompt

import conexao_banco

console = rich.console.Console()


def buscar_dados_pizza():
    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        SELECT
            pizza.id_pizza,
            pizza.nome_pizza,
            pizza.tamanho_pizza,
            pizza.preco_pizza,
            pizza.quantidade_vendida_pizza,
            categoria_pizza.nome_categoria_pizza
        FROM pizza
        INNER JOIN categoria_pizza
            ON pizza.id_categoria_pizza = categoria_pizza.id_categoria_pizza
        ORDER BY pizza.id_pizza;
    """

    cursor.execute(comando)
    lista_pizzas = cursor.fetchall()

    cursor.close()
    conexao.close()

    return lista_pizzas


def gerar_backup():
    try:
        lista_pizzas = buscar_dados_pizza()

        with open(
            "backup_pizzas.csv",
            mode="w",
            newline="",
            encoding="utf-8"
        ) as arquivo_csv:

            escritor = csv.writer(arquivo_csv)

            escritor.writerow([
                "id_pizza",
                "nome_pizza",
                "tamanho_pizza",
                "preco_pizza",
                "quantidade_vendida_pizza",
                "nome_categoria_pizza"
            ])

            escritor.writerows(lista_pizzas)

        console.print("\nBackup em CSV gerado com sucesso!", style="bold green")
        console.print("Arquivo: backup_pizzas.csv", style="green")

    except Exception as erro:
        console.print( f"\nErro ao gerar o backup: {erro}", style="bold red")


def menu_backup():
    console.print("\n--- GERAR BACKUP DA TABELA PIZZA ---", style="bold cyan")
    rich.prompt.Prompt.ask(
        "Pressione ENTER para gerar o backup",
        default=""
    )

    gerar_backup()
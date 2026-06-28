import rich.console
import rich.table
import rich.prompt

import conexao_banco
import crud_categoria_pizza

console = rich.console.Console()


def criar_pizza():
    lista_categorias_pizza = crud_categoria_pizza.listar_categorias_pizza()

    if not lista_categorias_pizza:
        console.print("Cadastre uma categoria antes de cadastrar uma pizza.")
        return

    lista_ids_categoria_pizza = [str(linha_categoria_pizza[0]) for linha_categoria_pizza in lista_categorias_pizza]

    nome_pizza = rich.prompt.Prompt.ask("Digite o nome da pizza")
    tamanho_pizza = rich.prompt.Prompt.ask("Digite o tamanho da pizza", choices=["Pequena", "Media", "Grande"])
    preco_pizza = rich.prompt.FloatPrompt.ask("Digite o preco da pizza")
    id_categoria_pizza_escolhida = rich.prompt.Prompt.ask("Escolha o ID da categoria da pizza", choices=lista_ids_categoria_pizza)

    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        INSERT INTO pizza (nome_pizza, tamanho_pizza, preco_pizza, id_categoria_pizza)
        VALUES (%s, %s, %s, %s);
    """
    cursor.execute(comando, (nome_pizza, tamanho_pizza, preco_pizza, id_categoria_pizza_escolhida))

    conexao.commit()
    cursor.close()
    conexao.close()

    console.print("Pizza cadastrada com sucesso!")


def listar_pizzas():
    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        SELECT pizza.id_pizza, pizza.nome_pizza, pizza.tamanho_pizza, pizza.preco_pizza,
               categoria_pizza.nome_categoria_pizza
        FROM pizza
        INNER JOIN categoria_pizza ON pizza.id_categoria_pizza = categoria_pizza.id_categoria_pizza
        ORDER BY pizza.id_pizza;
    """
    cursor.execute(comando)
    lista_pizzas = cursor.fetchall()

    cursor.close()
    conexao.close()

    tabela = rich.table.Table(title="Lista de Pizzas")
    tabela.add_column("ID")
    tabela.add_column("Nome")
    tabela.add_column("Tamanho")
    tabela.add_column("Preco")
    tabela.add_column("Categoria")

    for linha_pizza in lista_pizzas:
        tabela.add_row(
            str(linha_pizza[0]),
            linha_pizza[1],
            linha_pizza[2],
            str(linha_pizza[3]),
            linha_pizza[4]
        )

    console.print(tabela)

    return lista_pizzas


def atualizar_pizza():
    lista_pizzas = listar_pizzas()

    if not lista_pizzas:
        console.print("Nao existem pizzas cadastradas.")
        return

    lista_categorias_pizza = crud_categoria_pizza.listar_categorias_pizza()
    lista_ids_categoria_pizza = [str(linha_categoria_pizza[0]) for linha_categoria_pizza in lista_categorias_pizza]

    lista_ids_pizza = [str(linha_pizza[0]) for linha_pizza in lista_pizzas]

    id_pizza_escolhida = rich.prompt.Prompt.ask("Digite o ID da pizza que deseja atualizar", choices=lista_ids_pizza)
    novo_nome_pizza = rich.prompt.Prompt.ask("Digite o novo nome da pizza")
    novo_tamanho_pizza = rich.prompt.Prompt.ask("Digite o novo tamanho da pizza", choices=["Pequena", "Media", "Grande"])
    novo_preco_pizza = rich.prompt.FloatPrompt.ask("Digite o novo preco da pizza")
    nova_id_categoria_pizza = rich.prompt.Prompt.ask("Escolha a nova categoria da pizza", choices=lista_ids_categoria_pizza)

    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        UPDATE pizza
        SET nome_pizza = %s, tamanho_pizza = %s, preco_pizza = %s,
            id_categoria_pizza = %s
        WHERE id_pizza = %s;
    """
    cursor.execute(comando, (
        novo_nome_pizza, novo_tamanho_pizza, novo_preco_pizza,
        nova_id_categoria_pizza, id_pizza_escolhida
    ))

    conexao.commit()
    cursor.close()
    conexao.close()

    console.print("Pizza atualizada com sucesso!")


def deletar_pizza():
    lista_pizzas = listar_pizzas()

    if not lista_pizzas:
        console.print("Nao existem pizzas cadastradas.")
        return

    lista_ids_pizza = [str(linha_pizza[0]) for linha_pizza in lista_pizzas]

    id_pizza_escolhida = rich.prompt.Prompt.ask("Digite o ID da pizza que deseja excluir", choices=lista_ids_pizza)

    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = "DELETE FROM pizza WHERE id_pizza = %s;"
    cursor.execute(comando, (id_pizza_escolhida,))

    conexao.commit()
    cursor.close()
    conexao.close()

    console.print("Pizza excluida com sucesso!")


def menu_pizza():
    while True:
        console.print("\n--- MENU PIZZA ---")
        console.print("1. Cadastrar pizza")
        console.print("2. Listar pizzas")
        console.print("3. Atualizar pizza")
        console.print("4. Excluir pizza")
        console.print("5. Voltar ao menu principal")

        opcao_escolhida = rich.prompt.Prompt.ask("Escolha uma opcao", choices=["1", "2", "3", "4", "5"])

        if opcao_escolhida == "1":
            criar_pizza()
        elif opcao_escolhida == "2":
            listar_pizzas()
        elif opcao_escolhida == "3":
            atualizar_pizza()
        elif opcao_escolhida == "4":
            deletar_pizza()
        elif opcao_escolhida == "5":
            break
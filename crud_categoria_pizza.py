import rich.console
import rich.table
import rich.prompt

import conexao_banco

console = rich.console.Console()


def criar_categoria_pizza():
    nome_categoria_pizza = rich.prompt.Prompt.ask("Digite o nome da categoria:)")
    descricao_categoria_pizza = rich.prompt.Prompt.ask("Descricao da categoria")
    
    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        INSERT INTO categoria_pizza (nome_categoria_pizza, descricao_categoria_pizza)
        VALUES (%s, %s);
    """
    cursor.execute(comando, (nome_categoria_pizza, descricao_categoria_pizza))

    conexao.commit()
    cursor.close()
    conexao.close()

    console.print("Categoria cadastrada com sucesso!")


def listar_categorias_pizza():
    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = "SELECT id_categoria_pizza, nome_categoria_pizza, descricao_categoria_pizza FROM categoria_pizza ORDER BY id_categoria_pizza;"
    cursor.execute(comando)
    lista_categorias_pizza = cursor.fetchall()

    cursor.close()
    conexao.close()

    tabela = rich.table.Table(title="Lista de Categorias de Pizza")
    tabela.add_column("ID")
    tabela.add_column("Nome")
    tabela.add_column("Descricao")

    for linha_categoria_pizza in lista_categorias_pizza:
        tabela.add_row(str(linha_categoria_pizza[0]), linha_categoria_pizza[1], str(linha_categoria_pizza[2]))

    console.print(tabela)

    return lista_categorias_pizza


def atualizar_categoria_pizza():
    lista_categorias_pizza = listar_categorias_pizza()

    if not lista_categorias_pizza:
        console.print("Nao existem categorias cadastradas.")
        return

    lista_ids_categoria_pizza = [str(linha_categoria_pizza[0]) for linha_categoria_pizza in lista_categorias_pizza]

    id_categoria_pizza_escolhida = rich.prompt.Prompt.ask("Digite o ID da categoria que deseja atualizar", choices=lista_ids_categoria_pizza)
    novo_nome_categoria_pizza = rich.prompt.Prompt.ask("Digite o novo nome da categoria")
    nova_descricao_categoria_pizza = rich.prompt.Prompt.ask("Digite a nova descricao da categoria")

    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = """
        UPDATE categoria_pizza
        SET nome_categoria_pizza = %s, descricao_categoria_pizza = %s
        WHERE id_categoria_pizza = %s;
    """
    cursor.execute(comando, (novo_nome_categoria_pizza, nova_descricao_categoria_pizza, id_categoria_pizza_escolhida))

    conexao.commit()
    cursor.close()
    conexao.close()

    console.print("Categoria atualizada com sucesso!")


def deletar_categoria_pizza():
    lista_categorias_pizza = listar_categorias_pizza()

    if not lista_categorias_pizza:
        console.print("Nao existem categorias cadastradas.")
        return

    lista_ids_categoria_pizza = [str(linha_categoria_pizza[0]) for linha_categoria_pizza in lista_categorias_pizza]

    id_categoria_pizza_escolhida = rich.prompt.Prompt.ask("Digite o ID da categoria que deseja excluir", choices=lista_ids_categoria_pizza)

    conexao = conexao_banco.abrir_conexao()
    cursor = conexao.cursor()

    comando = "DELETE FROM categoria_pizza WHERE id_categoria_pizza = %s;"
    cursor.execute(comando, (id_categoria_pizza_escolhida,))

    conexao.commit()
    cursor.close()
    conexao.close()

    console.print("Categoria excluida com sucesso!")


def menu_categoria_pizza():
    while True:
        console.print("\n--- MENU CATEGORIA DE PIZZA ---")
        console.print("1. Cadastrar categoria")
        console.print("2. Listar categorias")
        console.print("3. Atualizar categoria")
        console.print("4. Excluir categoria")
        console.print("5. Voltar ao menu principal")

        opcao_escolhida = rich.prompt.Prompt.ask("Escolha uma opcao", choices=["1", "2", "3", "4", "5"])

        if opcao_escolhida == "1":
            criar_categoria_pizza()
        elif opcao_escolhida == "2":
            listar_categorias_pizza()
        elif opcao_escolhida == "3":
            atualizar_categoria_pizza()
        elif opcao_escolhida == "4":
            deletar_categoria_pizza()
        elif opcao_escolhida == "5":
            break

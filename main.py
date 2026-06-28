import rich.console
import rich.prompt
import crud_categoria_pizza
import crud_pizza
import pesquisa_avancada
import grafico
import pagina_web
import backup_dados

console = rich.console.Console()


def exibir_menu_principal():
    while True:
        console.print("\n============= PIZZARIA SERPA =============")
        console.print("1. CRUD da tabela Categoria de Pizza")
        console.print("2. CRUD da tabela Pizza")
        console.print("3. Pesquisa avancada de pizzas")
        console.print("4. Grafico de pizzas por categoria")
        console.print("5. Pagina web com o cardapio de pizzas")
        console.print("6. Gerar backup da tabela pizza")
        console.print("0. Sair")

        opcao_escolhida = rich.prompt.Prompt.ask("Escolha uma opcao", choices=["0", "1", "2", "3", "4", "5", "6"])

        if opcao_escolhida == "1":
            crud_categoria_pizza.menu_categoria_pizza()
        elif opcao_escolhida == "2":
            crud_pizza.menu_pizza()
        elif opcao_escolhida == "3":
            pesquisa_avancada.pesquisa_avancada_pizzas()
        elif opcao_escolhida == "4":
            grafico.gerar_grafico_pizzas()
        elif opcao_escolhida == "5":
            console.print("Iniciando a pagina web em http://127.0.0.1:5000 ...")
            pagina_web.iniciar_pagina_web()
        elif opcao_escolhida == "6":
            backup_dados.menu_backup()
        elif opcao_escolhida == "0":
            break


if __name__ == "__main__":
    exibir_menu_principal()

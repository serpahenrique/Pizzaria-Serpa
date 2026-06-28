from conexao_banco import abrir_conexao


def criar_tabelas():
    conexao = abrir_conexao()
    cursor = conexao.cursor()

    comando_tabela_categoria_pizza = """
        CREATE TABLE IF NOT EXISTS categoria_pizza (
            id_categoria_pizza SERIAL PRIMARY KEY,
            nome_categoria_pizza VARCHAR(100) NOT NULL,
            descricao_categoria_pizza VARCHAR(255)
        );
    """

    comando_tabela_pizza = """
        CREATE TABLE IF NOT EXISTS pizza (
            id_pizza SERIAL PRIMARY KEY,
            nome_pizza VARCHAR(100) NOT NULL,
            tamanho_pizza VARCHAR(50) NOT NULL,
            preco_pizza NUMERIC(10, 2) NOT NULL,
            quantidade_vendida_pizza INTEGER NOT NULL,
            id_categoria_pizza INTEGER NOT NULL,
            FOREIGN KEY (id_categoria_pizza) REFERENCES categoria_pizza (id_categoria_pizza)
        );
    """

    cursor.execute(comando_tabela_categoria_pizza)
    cursor.execute(comando_tabela_pizza)

    conexao.commit()
    cursor.close()
    conexao.close()

    print("Tabelas criadas com sucesso!")


if __name__ == "__main__":
    criar_tabelas()

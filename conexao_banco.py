import psycopg2

ENDERECO_HOST = "ep-small-resonance-acnwuhoy-pooler.sa-east-1.aws.neon.tech"
NOME_BANCO = "neondb"
NOME_USUARIO = "neondb_owner"
SENHA_USUARIO = "npg_iwh2oJG7ubpg"
PORTA_CONEXAO = "5432"


def abrir_conexao():
    conexao = psycopg2.connect(
        host=ENDERECO_HOST,
        dbname=NOME_BANCO,
        user=NOME_USUARIO,
        password=SENHA_USUARIO,
        port=PORTA_CONEXAO,
        sslmode="require"
    )
    return conexao

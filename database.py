import sqlite3
import os

PASTA = "arquivos"
CAMINHO_BANCO = os.path.join(PASTA, "biblioteca.db")


def inicializar_diretorio():
    if not os.path.exists(PASTA):
        os.makedirs(PASTA)


def conectar():
    inicializar_diretorio()
    conn = sqlite3.connect(CAMINHO_BANCO)
    conn.row_factory = sqlite3.Row
    return conn


def executar_dml_ddl(query, parametros=()):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(query, parametros)
    conn.commit()
    conn.close()


def executar_dql(query, parametros=()):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(query, parametros)
    resultado = [dict(linha) for linha in cursor.fetchall()]
    conn.close()
    return resultado


if __name__ == "__main__":
    query_criar = """
    CREATE TABLE IF NOT EXISTS livros (
        isbn TEXT PRIMARY KEY,
        titulo TEXT NOT NULL,
        autor TEXT NOT NULL
    );
    """

    query_insert = """
    INSERT INTO livros (isbn, titulo, autor)
    VALUES (?, ?, ?);
    """

    query_update = """
    UPDATE livros
    SET autor = ?
    WHERE isbn = ?;
    """

    query_select = "SELECT * FROM livros;"

    executar_dml_ddl(query_criar)
    executar_dml_ddl(query_insert, ("1", "Dom Casmurro", "Machado de Assis"))
    executar_dml_ddl(query_update, ("Machado de Assis", "1"))

    resultado = executar_dql(query_select)
    print(resultado)
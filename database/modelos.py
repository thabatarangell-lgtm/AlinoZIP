from database.connection import conectar

#cria a tabela de conversas e mensagens no banco de dados
def criar_tabelas():

    conexao = conectar()
    cursor = conexao.cursor()

    # Tabela de conversas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Tabela de mensagens
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mensagens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversa_id INTEGER NOT NULL,
            remetente TEXT NOT NULL,
            conteudo TEXT NOT NULL,
            data_envio DATETIME DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (conversa_id)
            REFERENCES conversas(id)
        )
    """)

    conexao.commit()
    conexao.close()

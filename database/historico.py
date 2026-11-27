from database.connection import conectar

#cria a tabela de conversas e mensagens no banco de dados
def criar_conversa(titulo="Nova conversa"):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute( #cria uma nova conversa no banco de dados com o título fornecido
        "INSERT INTO conversas (titulo) VALUES (?)",
        (titulo,)
    )

    conversa_id = cursor.lastrowid

    conexao.commit()
    conexao.close()

    return conversa_id


def salvar_mensagem(conversa_id, remetente, conteudo):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO mensagens
        (conversa_id, remetente, conteudo)
        VALUES (?, ?, ?)
    """, (conversa_id, remetente, conteudo))

    conexao.commit()
    conexao.close()


def recuperar_mensagens(conversa_id):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT remetente, conteudo
        FROM mensagens
        WHERE conversa_id = ?
        ORDER BY id ASC
    """, (conversa_id,))

    mensagens = cursor.fetchall()

    conexao.close()

    return mensagens

def obter_ultima_conversa():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id
        FROM conversas
        ORDER BY id DESC
        LIMIT 1
    """)

    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return resultado["id"]

    return None

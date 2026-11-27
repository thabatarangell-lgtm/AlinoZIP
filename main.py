
from database.modelos import criar_tabelas

from database.historico import (
    criar_conversa,
    recuperar_mensagens,
    obter_ultima_conversa
)

from chatbot.api import enviar_mensagem, historico


# Inicialização do banco
criar_tabelas()

# Recupera a última conversa
conversa_id = obter_ultima_conversa()

# Se não existir nenhuma conversa, cria uma
if conversa_id is None:
    conversa_id = criar_conversa()

# Recupera as mensagens anteriores
mensagens_salvas = recuperar_mensagens(conversa_id)

for mensagem in mensagens_salvas:

    historico.append({
        "role": "user" if mensagem["remetente"] == "usuario" else "assistant",
        "content": mensagem["conteudo"]
    })


print("================================")
print("       ALINOZIP - ALINO")
print("================================")

print("Digite 'sair' para encerrar.")
print("Digite 'limpar' para iniciar uma nova conversa.\n")


while True:

    mensagem = input("Você: ")

    if mensagem.lower() == "sair":
        print("\nAlino: Até a próxima, humano!")
        break

    if mensagem.lower() == "limpar":

        historico.clear()
        conversa_id = criar_conversa()

        print("\nAlino: Nova conversa iniciada!\n")
        continue

    try:

        resposta = enviar_mensagem(mensagem, conversa_id)

        print("\nAlino:", resposta, "\n")

    except Exception as erro:

        print("\nErro ao conversar com Alino:", erro, "\n")

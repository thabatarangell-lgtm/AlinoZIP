from database.modelos import criar_tabelas
from database.historico import (
    criar_conversa,
    obter_ultima_conversa,
    recuperar_mensagens
)
from chatbot.api import historico
from interfaces.janela_principal import JanelaPrincipal

criar_tabelas()

conversa_id = obter_ultima_conversa()

if conversa_id is None:
    conversa_id = criar_conversa()

mensagens_salvas = recuperar_mensagens(conversa_id)

for mensagem in mensagens_salvas:
    historico.append({
        "role": "user" if mensagem["remetente"] == "usuario" else "assistant",
        "content": mensagem["conteudo"]
    })

app = JanelaPrincipal(conversa_id)
app.mainloop()
import os

from dotenv import load_dotenv
from groq import Groq

from chatbot.personalidades import PERSONALIDADE_ALINO
from database.historico import salvar_mensagem

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Chave da Groq API não encontrada!")

cliente = Groq(api_key=api_key)

historico = []


def enviar_mensagem(mensagem, conversa_id):

    historico.append({
        "role": "user",
        "content": mensagem
    })

    try:
        mensagens = [
            {
                "role": "system",
                "content": PERSONALIDADE_ALINO
            }
        ] + historico

        resposta = cliente.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=mensagens
        )

        texto_resposta = resposta.choices[0].message.content

        historico.append({
            "role": "assistant",
            "content": texto_resposta
        })

        salvar_mensagem(conversa_id, "usuario", mensagem)
        salvar_mensagem(conversa_id, "alino", texto_resposta)

        return texto_resposta

    except Exception:
        historico.pop()
        raise

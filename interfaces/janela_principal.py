
import customtkinter as ctk
import threading

from chatbot.api import enviar_mensagem as enviar_mensagem_api


class JanelaPrincipal(ctk.CTk):

    def __init__(self, conversa_id):
        super().__init__()

        self.conversa_id = conversa_id

        # Configurações da janela
        self.title("ALINOZIP")
        self.geometry("1100x700")
        self.minsize(900, 600)

        # Tema
        ctk.set_appearance_mode("dark")
        self.configure(fg_color="#050906")

        # Estrutura principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.criar_menu()
        self.criar_area_principal()

    def criar_menu(self):

        self.menu = ctk.CTkFrame(
            self,
            width=230,
            corner_radius=15,
            fg_color="#08110C",
            border_width=1,
            border_color="#174D30"
        )

        self.menu.grid(
            row=0, column=0,
            padx=10, pady=10,
            sticky="nsew"
        )

        self.menu.grid_propagate(False)

        # Logo
        self.logo = ctk.CTkLabel(
            self.menu,
            text="◉  ALINOZIP",
            font=("Arial", 25, "bold"),
            text_color="#65D994"
        )
        self.logo.pack(pady=(30, 45))

        # Opções do menu
        opcoes = [
            "Conversas",
            "Materiais de Estudo",
            "Laboratório",
            "Configurações"
        ]

        for opcao in opcoes:
            botao = ctk.CTkButton(
                self.menu,
                text=opcao,
                height=48,
                corner_radius=10,
                fg_color="transparent",
                hover_color="#173D28",
                text_color="#C6D8CC",
                anchor="w",
                font=("Arial", 15)
            )

            botao.pack(fill="x", padx=15, pady=7)

        # Identidade do planeta
        self.planeta = ctk.CTkLabel(
            self.menu,
            text="◉\n\nL I T H E R Z I P\n\nAPRENDER É EXPLORAR\nNOVOS MUNDOS.",
            font=("Arial", 13),
            text_color="#438C60"
        )

        self.planeta.pack(side="bottom", pady=35)

    def criar_area_principal(self):

        self.area = ctk.CTkFrame(
            self,
            corner_radius=15,
            fg_color="#050906",
            border_width=1,
            border_color="#174D30"
        )

        self.area.grid(
            row=0, column=1,
            padx=(0, 10), pady=10,
            sticky="nsew"
        )

        self.area.grid_columnconfigure(0, weight=1)
        self.area.grid_rowconfigure(1, weight=1)

        # Cabeçalho
        self.cabecalho = ctk.CTkFrame(
            self.area,
            height=100,
            fg_color="#08110C",
            corner_radius=10
        )

        self.cabecalho.grid(
            row=0, column=0,
            sticky="ew",
            padx=10, pady=10
        )

        ctk.CTkLabel(
            self.cabecalho,
            text="◉  Alino",
            font=("Arial", 24, "bold"),
            text_color="#E0F2E6"
        ).pack(anchor="w", padx=25, pady=(18, 0))

        ctk.CTkLabel(
            self.cabecalho,
            text="● Online  |  Seu companheiro de estudos",
            font=("Arial", 13),
            text_color="#65D994"
        ).pack(anchor="w", padx=65)

        # Área de mensagens
        self.conversa = ctk.CTkScrollableFrame(
            self.area,
            fg_color="transparent"
        )

        self.conversa.grid(
            row=1, column=0,
            sticky="nsew",
            padx=20, pady=10
        )

        # Área de digitação
        self.compositor = ctk.CTkFrame(
            self.area,
            fg_color="#08110C",
            corner_radius=30,
            border_width=1,
            border_color="#398B58"
        )

        self.compositor.grid(
            row=2, column=0,
            sticky="ew",
            padx=20, pady=20
        )

        self.compositor.grid_columnconfigure(0, weight=1)

        self.entrada = ctk.CTkEntry(
            self.compositor,
            placeholder_text="Digite sua mensagem...",
            height=50,
            corner_radius=25,
            border_width=0,
            fg_color="transparent",
            font=("Arial", 15)
        )

        self.entrada.grid(
            row=0, column=0,
            sticky="ew",
            padx=(20, 5),
            pady=5
        )

        # Enviar mensagem com Enter
        self.entrada.bind(
            "<Return>",
            lambda evento: self.enviar_mensagem()
        )

        # Botão de envio
        self.botao_enviar = ctk.CTkButton(
            self.compositor,
            text="➤",
            width=45,
            height=45,
            corner_radius=25,
            fg_color="#174D30",
            hover_color="#267A49",
            text_color="#8FFFB3",
            font=("Arial", 22, "bold"),
            command=self.enviar_mensagem
        )

        self.botao_enviar.grid(
            row=0, column=1,
            padx=8, pady=5
        )

    def adicionar_mensagem(self, texto, remetente):

        cor = "#174D30" if remetente == "usuario" else "#101C14"
        alinhamento = "e" if remetente == "usuario" else "w"

        mensagem = ctk.CTkLabel(
            self.conversa,
            text=texto,
            fg_color=cor,
            text_color="#E0F2E6",
            corner_radius=15,
            font=("Arial", 15),
            wraplength=650,
            justify="left"
        )

        mensagem.pack(
            anchor=alinhamento,
            padx=10,
            pady=8
        )

        self.conversa._parent_canvas.yview_moveto(1.0)

    def enviar_mensagem(self):

        texto = self.entrada.get().strip()

        if not texto:
            return

        self.entrada.delete(0, "end")

        self.adicionar_mensagem(texto, "usuario")

        self.botao_enviar.configure(
            state="disabled",
            text="..."
        )

        threading.Thread(
            target=self.processar_resposta,
            args=(texto,),
            daemon=True
        ).start()

    def processar_resposta(self, texto):

        try:
            resposta = enviar_mensagem_api(
                texto,
                self.conversa_id
            )

            self.after(
                0,
                lambda: self.finalizar_resposta(resposta)
            )

        except Exception as erro:
            self.after(
                0,
                lambda: self.finalizar_resposta(
                    f"Não consegui responder agora. Erro: {erro}"
                )
            )

    def finalizar_resposta(self, resposta):

        self.adicionar_mensagem(resposta, "alino")

        self.botao_enviar.configure(
            state="normal",
            text="➤"
        )


if __name__ == "__main__":

    from database.modelos import criar_tabelas

    from database.historico import (
        criar_conversa,
        obter_ultima_conversa
    )

    criar_tabelas()

    conversa_id = obter_ultima_conversa()

    if conversa_id is None:
        conversa_id = criar_conversa()

    app = JanelaPrincipal(conversa_id)
    app.mainloop()

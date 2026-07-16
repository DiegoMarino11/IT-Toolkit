import customtkinter as ctk


class Sidebar(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, width=220, corner_radius=0)

        self.grid_rowconfigure(8, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="IT Toolkit",
            font=("Segoe UI", 24, "bold")
        )
        titulo.pack(pady=(30, 40))

        botoes = [
            "🏠 Dashboard",
            "🖥 Sistema",
            "🌐 Rede",
            "📡 Scanner",
            "📄 Relatórios",
            "⚙ Configurações"
        ]

        for nome in botoes:
            botao = ctk.CTkButton(
                self,
                text=nome,
                height=40
            )
            botao.pack(fill="x", padx=15, pady=6)
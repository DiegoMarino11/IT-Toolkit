import customtkinter as ctk


class Header(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, height=70, corner_radius=10)

        self.pack_propagate(False)

        titulo = ctk.CTkLabel(
            self,
            text="Dashboard",
            font=("Segoe UI", 26, "bold")
        )

        titulo.pack(side="left", padx=20)

        usuario = ctk.CTkLabel(
            self,
            text="👤 Diego",
            font=("Segoe UI", 15)
        )

        usuario.pack(side="right", padx=20)
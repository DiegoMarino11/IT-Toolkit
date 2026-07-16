import customtkinter as ctk


class Card(ctk.CTkFrame):

    def __init__(self, master, titulo, valor):

        super().__init__(
            master,
            corner_radius=15,
            width=250,
            height=150
        )

        self.grid_propagate(False)

        titulo_label = ctk.CTkLabel(
            self,
            text=titulo,
            font=("Segoe UI", 18, "bold")
        )
        titulo_label.pack(pady=(20, 5))

        self.valor_label = ctk.CTkLabel(
            self,
            text=valor,
            font=("Segoe UI", 32)
        )
        self.valor_label.pack()

    def set_value(self, value):
        self.valor_label.configure(text=value)
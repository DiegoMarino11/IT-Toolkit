import customtkinter as ctk

from ui.components.card import Card


class Dashboard(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.grid_columnconfigure((0,1), weight=1)

        self.grid_rowconfigure((0,1), weight=1)

        Card(self,"🖥 CPU","17%").grid(
            row=0,
            column=0,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        Card(self,"💾 RAM","42%").grid(
            row=0,
            column=1,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        Card(self,"💽 Disco","210 GB").grid(
            row=1,
            column=0,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        Card(self,"🌐 Rede","Online").grid(
            row=1,
            column=1,
            padx=15,
            pady=15,
            sticky="nsew"
        )
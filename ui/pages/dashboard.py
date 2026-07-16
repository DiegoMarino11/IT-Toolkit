import customtkinter as ctk

from ui.components.card import Card
from core.system import get_cpu, get_ram, get_disk


class Dashboard(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure((0, 1), weight=1)

        cpu = get_cpu()
        ram = get_ram()
        disk = get_disk()

        Card(
            self,
            "🖥 CPU",
            f"{cpu:.1f}%"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        Card(
            self,
            "💾 RAM",
            f"{ram:.1f}%"
        ).grid(
            row=0,
            column=1,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        Card(
            self,
            "💽 Disco",
            f"{disk:.1f}%"
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        Card(
            self,
            "🌐 Rede",
            "Online"
        ).grid(
            row=1,
            column=1,
            padx=15,
            pady=15,
            sticky="nsew"
        )
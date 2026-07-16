import customtkinter as ctk

from ui.components.widgets.card import Card
from core.system import get_cpu, get_ram, get_disk


class Dashboard(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure((0, 1), weight=1)

        # CPU
        self.cpu_card = Card(
            self,
            "🖥 CPU",
            "--%"
        )
        self.cpu_card.grid(
            row=0,
            column=0,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        # RAM
        self.ram_card = Card(
            self,
            "💾 RAM",
            "--%"
        )
        self.ram_card.grid(
            row=0,
            column=1,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        # Disco
        self.disk_card = Card(
            self,
            "💽 Disco",
            "--%"
        )
        self.disk_card.grid(
            row=1,
            column=0,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        # Rede
        self.network_card = Card(
            self,
            "🌐 Rede",
            "Online"
        )
        self.network_card.grid(
            row=1,
            column=1,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        # Inicia a atualização automática
        self.atualizar_dashboard()

    def atualizar_dashboard(self):

        self.cpu_card.set_value(f"{get_cpu():.1f}%")
        self.ram_card.set_value(f"{get_ram():.1f}%")
        self.disk_card.set_value(f"{get_disk():.1f}%")

        # Atualiza novamente em 1 segundo
        self.after(1000, self.atualizar_dashboard)
import customtkinter as ctk

from ui.components.navigation.sidebar import Sidebar
from ui.components.layout.header import Header
from ui.pages.dashboard import Dashboard
from ui.components.widgets.card import Card


def start():

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()

    app.title("IT Toolkit")
    app.geometry("1280x720")
    app.minsize(1000,600)

    app.grid_columnconfigure(1, weight=1)
    app.grid_rowconfigure(0, weight=1)

    sidebar = Sidebar(app)
    sidebar.grid(row=0,column=0,sticky="ns")

    content = ctk.CTkFrame(app, fg_color="transparent")
    content.grid(row=0,column=1,sticky="nsew",padx=15,pady=15)

    content.grid_rowconfigure(1,weight=1)
    content.grid_columnconfigure(0,weight=1)

    header = Header(content)
    header.grid(row=0,column=0,sticky="ew",pady=(0,15))

    dashboard = Dashboard(content)

    dashboard.grid(
        row=1,
        column=0,
        sticky="nsew"
    )

    app.mainloop()
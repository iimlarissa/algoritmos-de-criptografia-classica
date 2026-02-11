import customtkinter as ctk

ctk.set_appearance_mode("light")

# Cores
COLOR_PRIMARY = ("#673AB7", "#B39DDB")
COLOR_TEXT = ("#37068C", "#D2BAFF")
COLOR_HOVER = ("#4527A0", "#9575CD")

# Fontes
TITLE_FONT = ("Arial", 24, "bold")
LABEL_FONT = ("Arial", 17, "bold")
BUTTON_FONT = ("Arial", 16)

# Botão padrão
def style_button(master, text, command):
    return ctk.CTkButton(
        master,
        text=text,
        command=command,
        width=300,
        height=50,
        corner_radius=10,
        font=BUTTON_FONT,
        fg_color=COLOR_PRIMARY,
        hover_color=COLOR_HOVER,
        text_color="white"
    )

# Label de título
def title_label(master, text):
    return ctk.CTkLabel(
        master,
        text=text,
        font=TITLE_FONT,
        text_color=COLOR_TEXT
    )

# Label de texto
def normal_label(master, text):
    return ctk.CTkLabel(
        master,
        text=text,
        font=LABEL_FONT,
        text_color=COLOR_TEXT
    )

# Caixa de texto padrão
def text_box(master):
    return ctk.CTkTextbox(
        master,
        width=500,
        height=100,
        font=LABEL_FONT,
        corner_radius=10,
        border_width=2,
        border_color=COLOR_PRIMARY[0]
    )

# Campo de chave padrão
def key_entry(master):
    return ctk.CTkEntry(
        master,
        width=500,
        height=40,
        placeholder_text="Insira a chave aqui...",
        font=LABEL_FONT,
        corner_radius=10,
        border_width=2,
        border_color=COLOR_PRIMARY[0]
    )

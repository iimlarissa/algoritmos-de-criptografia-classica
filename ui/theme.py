import customtkinter as ctk

ctk.set_appearance_mode("light")

# Cores
COLOR_BG = "#000029"
COLOR_CARD = "#CCD3FB"
COLOR_PRIMARY = "#000051"
COLOR_ACCENT = "#173DED"
COLOR_TEXT_MAIN = "#E0E0E0"
COLOR_TEXT_DIM = "#000029"


# Fontes
TITLE_FONT = ("Segoe UI", 24, "bold")
LABEL_FONT = ("Segoe UI", 16, "bold")
BUTTON_FONT = ("Segoe UI", 16, "bold")

# Botão padrão
def style_button(master, text, command):
    return ctk.CTkButton(
        master,
        text=text,
        command=command,
        width=300,
        height=45,
        corner_radius=12,
        font=BUTTON_FONT,
        fg_color=COLOR_PRIMARY,
        hover_color=COLOR_ACCENT,
        text_color=COLOR_TEXT_MAIN
    )

# Label de título
def title_label(master, text):
    return ctk.CTkLabel(
        master,
        text=text,
        font=TITLE_FONT,
        text_color=COLOR_PRIMARY
    )

# Label de texto
def normal_label(master, text):
    return ctk.CTkLabel(
        master,
        text=text,
        font=LABEL_FONT,
        text_color=COLOR_ACCENT
    )

# Caixa de texto padrão
def text_box(master):
    return ctk.CTkTextbox(
        master,
        width=500,
        height=100,
        font=("Consolas", 14),
        corner_radius=12,
        ##border_width=2,
        ##border_color=COLOR_ACCENT,
        fg_color=COLOR_CARD,
        text_color=COLOR_PRIMARY
    )

# Campo de chave padrão
def key_entry(master):
    return ctk.CTkEntry(
        master,
        width=500,
        height=40,
        placeholder_text="Insira a chave aqui...",
        font=("Consolas", 14),
        corner_radius=12,
        border_width=0,
        ##border_color=COLOR_ACCENT,
        fg_color=COLOR_CARD,
        text_color=COLOR_PRIMARY
    )

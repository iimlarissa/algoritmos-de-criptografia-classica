import customtkinter as ctk

ctk.set_appearance_mode("dark")

# Cores
COLOR_BG = "#1A1B1E"
COLOR_PRIMARY = "#2D5A53"
COLOR_ACCENT = "#4DB6AC"
COLOR_TEXT_MAIN = "#E0E0E0"
COLOR_TEXT_DIM = "#9E9E9E"
COLOR_BORDER = "#3F444C"

# Fontes
TITLE_FONT = ("Segoe UI", 24, "bold")
LABEL_FONT = ("Segoe UI", 16, "bold")
BUTTON_FONT = ("Segoe UI", 16, "bold")

# Botão padrão
def style_button(master, text, command, primary=True):
    return ctk.CTkButton(
        master,
        text=text,
        command=command,
        width=300,
        height=45,
        corner_radius=8,
        font=BUTTON_FONT,
        fg_color=COLOR_PRIMARY if primary else "transparent",
        hover_color=COLOR_ACCENT,
        border_width=0 if primary else 1,
        border_color=COLOR_ACCENT,
        text_color=COLOR_TEXT_MAIN
    )

# Label de título
def title_label(master, text):
    return ctk.CTkLabel(
        master,
        text=text,
        font=TITLE_FONT,
        text_color=COLOR_ACCENT
    )

# Label de texto
def normal_label(master, text, dim=False):
    return ctk.CTkLabel(
        master,
        text=text,
        font=LABEL_FONT,
        text_color=COLOR_TEXT_DIM if dim else COLOR_TEXT_MAIN
    )

# Caixa de texto padrão
def text_box(master):
    return ctk.CTkTextbox(
        master,
        width=500,
        height=100,
        font=("Consolas", 14),
        corner_radius=8,
        border_width=2,
        border_color=COLOR_BORDER,
        fg_color="#25262B",
        text_color=COLOR_TEXT_MAIN
    )

# Campo de chave padrão
def key_entry(master):
    return ctk.CTkEntry(
        master,
        width=500,
        height=40,
        placeholder_text="Insira a chave aqui...",
        font=("Consolas", 14),
        corner_radius=8,
        border_width=2,
        border_color=COLOR_BORDER,
        fg_color="#25262B",
        text_color=COLOR_TEXT_MAIN
    )

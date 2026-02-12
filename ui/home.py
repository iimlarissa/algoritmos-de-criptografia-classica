import customtkinter as ctk

from ui import theme
from ui.cipher_screen import CipherScreen
from ui.theme import style_button, title_label

# Importação dos módulos de cifra
import core.substitution_cipher as caesar
import core.transposition_cipher as columnar
import core.XOR_cipher as xor

class HomeScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(expand=True, padx=50)

        icon_label = ctk.CTkLabel(
            self.main_container,
            text="🔐",
            font=("Segoe UI Emoji", 80),
            text_color=theme.COLOR_ACCENT
        )
        icon_label.pack(pady=(20, 10))

        title = title_label(
            self.main_container,
            "Escolha uma cifra clássica para criptografar ou descriptografar mensagens"
        ).pack(pady=(0, 30))

        btn_caesar = style_button (
            self.main_container,
            text="Cifra de Substituição - César",
            command=lambda: master.show_frame(
                CipherScreen, 
                caesar, 
                "Cifra de Substituição - César",
                HomeScreen
            )
        )
        btn_caesar.pack(pady=10)

        btn_columnar = style_button(
            self.main_container,
            text="Cifra de Transposição - Colunar",
            command=lambda: master.show_frame(
                CipherScreen, 
                columnar, 
                "Cifra de Transposição - Colunar",
                HomeScreen
            )
        )
        btn_columnar.pack(pady=10)

        btn_xor = style_button(
            self.main_container,
            text="Cifra XOR",
            command=lambda: master.show_frame(
                CipherScreen, 
                xor, 
                "Cifra XOR",
                HomeScreen
            )
        )
        btn_xor.pack(pady=10)

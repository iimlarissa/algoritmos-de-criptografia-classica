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
        
        self.card = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.card.pack(expand=True, padx=70, pady=70)

        title = title_label(
            self.card,
            "Escolha uma cifra clássica para criptografar ou descriptografar mensagens"
        )
        title.pack(pady=(20, 30))

        btn_caesar = style_button (
            self.card,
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
            self.card,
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
            self.card,
            text="Cifra XOR",
            command=lambda: master.show_frame(
                CipherScreen, 
                xor, 
                "Cifra XOR",
                HomeScreen
            )
        )
        btn_xor.pack(pady=10)

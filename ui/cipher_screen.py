import customtkinter as ctk

from ui.theme import style_button, title_label, normal_label, text_box, key_entry

class CipherScreen(ctk.CTkFrame):
    def __init__(self, master, cipher_module, title_text, back_screen):
        super().__init__(master, fg_color="transparent")

        self.cipher = cipher_module
        self.back_screen = back_screen

        btn_back = style_button(
            self,
            "↩",
            lambda: master.show_frame(self.back_screen),
        )
        btn_back.configure(width=120, height=40, font=("Arial", 30))
        btn_back.pack(anchor="nw", pady=20, padx=20)
        
        self.card = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.card.pack(expand=True, padx=70, pady=70)
        
        title = title_label(self.card, title_text)
        title.pack(pady=(0, 20))

        #2 Grupo: Texto claro
        self.group_text = ctk.CTkFrame(self.card, fg_color="transparent")
        self.group_text.pack(pady=10, fill="x")

        normal_label(self.group_text, "Texto Claro:").pack(anchor="w", padx=5)
        self.entry_text = text_box(self.group_text)
        self.entry_text.pack(fill="x", pady=5)

        # Chave
        self.group_key = ctk.CTkFrame(self.card, fg_color="transparent")
        self.group_key.pack(pady=10, fill="x")

        normal_label(self.group_key, "Chave:").pack(side="left",anchor="w", padx=5)
        self.entry_key = key_entry(self.group_key)
        self.entry_key.pack(side="right", fill="x", pady=5)

        #Container de Botões
        self.button_container = ctk.CTkFrame(self.card, fg_color="transparent")
        self.button_container.pack(pady=20)

        btn_encrypt = style_button(self.button_container, "Criptografar", self.encrypt_text)
        btn_encrypt.configure(width=195)
        btn_encrypt.pack(side="left", padx=10)

        btn_decrypt = style_button(self.button_container, "Descriptografar", self.decrypt_text)
        btn_decrypt.configure(width=195)
        btn_decrypt.pack(side="right", padx=10)

        #5 Grupo: Resultado
        self.group_res = ctk.CTkFrame(self.card, fg_color="transparent")
        self.group_res.pack(pady=10, fill="x")

        normal_label(self.group_res, "Resultado:").pack(anchor="w", padx=5)
        self.result_box = text_box(self.group_res)
        self.result_box.configure(state="disabled")
        self.result_box.pack(fill="x", pady=5)

    def _update_result(self, content):
        self.result_box.configure(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.insert("end", content)
        self.result_box.configure(state="disabled")

    def encrypt_text(self):
        text = self.entry_text.get("1.0", "end").strip()
        key = self._parse_key(self.entry_key.get().strip())

        result = self.cipher.encrypt(text, key)
        self._update_result(result)

    def decrypt_text(self):
        text = self.entry_text.get("1.0", "end").strip()
        key = self._parse_key(self.entry_key.get().strip())

        result = self.cipher.decrypt(text, key)
        self._update_result(result)

    def _parse_key(self, key):
        try:
            return int(key)
        except ValueError:
            return key

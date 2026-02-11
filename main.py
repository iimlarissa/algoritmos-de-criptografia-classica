import customtkinter as ctk
from ui.home import HomeScreen

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Crypto security")
        self.geometry("1100x800")
        
        self._current_frame = None
        self.show_frame(HomeScreen)

    def show_frame(self, frame_class, *args):
        if self._current_frame is not None:
            self._current_frame.destroy()

        self._current_frame = frame_class(self, *args)
        self._current_frame.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()

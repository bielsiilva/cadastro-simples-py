import tkinter as tk

class TelaBase(tk.Tk):
    def __init__(self, titulo=""):
        super().__init__()
        self.title(titulo)
        self.geometry("1050x800")
        self.configure(bg="#f8f8f8")
        self.state("zoomed")

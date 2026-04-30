import tkinter as tk
from app.view.Campos_Aplicativo import Campos_Aplicativo


class AppTkinter(tk.Tk):
    def __init__(self):
        super().__init__()
        
        # Configurações da janela principal
        self.title("Gerenciador de Usuários")
        self.geometry("500x600")
        self.resizable(False, False)
        
        # Estilo de fonte
        self.font_padrao = ("Arial", 10)
        self.font_titulo = ("Arial", 14, "bold")
        
        # Cria os campos e a interface
        self.campos = Campos_Aplicativo(self)
    
    def run_app(self):
        """Inicia o loop principal do tkinter"""
        self.mainloop()

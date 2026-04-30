import tkinter as tk
from tkinter import messagebox
from app.model.ListaUsers import repo


class Campos_Aplicativo:
    def __init__(self, parent):
        self.parent = parent
        self.repo = repo
        
        # Frame principal
        frame_principal = tk.Frame(parent, padx=15, pady=15)
        frame_principal.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = tk.Label(
            frame_principal,
            text="Cadastro de Usuários",
            font=parent.font_titulo
        )
        titulo.pack(pady=(0, 15))
        
        # Frame dos campos
        frame_campos = tk.LabelFrame(
            frame_principal,
            text="Dados do Usuário",
            padx=10,
            pady=10,
            font=parent.font_padrao
        )
        frame_campos.pack(fill=tk.X, pady=(0, 15))
        
        # Campo Nome
        tk.Label(frame_campos, text="Nome:", font=parent.font_padrao).pack(anchor=tk.W)
        self.entry_nome = tk.Entry(frame_campos, font=parent.font_padrao, width=40)
        self.entry_nome.pack(pady=(0, 10))
        
        # Campo Email
        tk.Label(frame_campos, text="E-mail:", font=parent.font_padrao).pack(anchor=tk.W)
        self.entry_email = tk.Entry(frame_campos, font=parent.font_padrao, width=40)
        self.entry_email.pack(pady=(0, 10))
        
        # Campo CPF
        tk.Label(frame_campos, text="CPF:", font=parent.font_padrao).pack(anchor=tk.W)
        self.entry_cpf = tk.Entry(frame_campos, font=parent.font_padrao, width=40)
        self.entry_cpf.pack(pady=(0, 10))
        
        # Campo Telefone
        tk.Label(frame_campos, text="Telefone:", font=parent.font_padrao).pack(anchor=tk.W)
        self.entry_telefone = tk.Entry(frame_campos, font=parent.font_padrao, width=40)
        self.entry_telefone.pack(pady=(0, 10))
        
        # Frame dos botões
        frame_botoes = tk.Frame(frame_campos)
        frame_botoes.pack(pady=10)
        
        # Botão Submit
        btn_submit = tk.Button(
            frame_botoes,
            text="Cadastrar",
            command=self.__cadastrar,
            bg="#4CAF50",
            fg="white",
            font=parent.font_padrao,
            width=15
        )
        btn_submit.pack(side=tk.LEFT, padx=5)
        
        # Botão Limpar
        btn_limpar = tk.Button(
            frame_botoes,
            text="Limpar Campos",
            command=self.__limpar_campos,
            bg="#2196F3",
            fg="white",
            font=parent.font_padrao,
            width=15
        )
        btn_limpar.pack(side=tk.LEFT, padx=5)
        
        # Frame da Lista
        frame_lista = tk.LabelFrame(
            frame_principal,
            text="Usuários Cadastrados",
            padx=10,
            pady=10,
            font=parent.font_padrao
        )
        frame_lista.pack(fill=tk.BOTH, expand=True)
        
        # Listbox com Scrollbar
        scrollbar = tk.Scrollbar(frame_lista)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.listbox_usuarios = tk.Listbox(
            frame_lista,
            yscrollcommand=scrollbar.set,
            font=("Arial", 9),
            height=12
        )
        self.listbox_usuarios.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox_usuarios.yview)
        
        # Botão Excluir
        btn_excluir = tk.Button(
            frame_lista,
            text="Excluir Selecionado",
            command=self.exclude_user,
            bg="#f44336",
            fg="white",
            font=parent.font_padrao
        )
        btn_excluir.pack(pady=10)
        
        # Carrega a lista inicial
        self.update_list()
    
    def __cadastrar(self):
        """Captura os dados dos campos e cadastra o usuário"""
        nome = self.entry_nome.get().strip()
        email = self.entry_email.get().strip()
        cpf = self.entry_cpf.get().strip()
        telefone = self.entry_telefone.get().strip()
        
        # Validação básica
        if not all([nome, email, cpf, telefone]):
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return
        
        # Cria o dicionário do usuário
        usuario = {
            "nome": nome,
            "email": email,
            "cpf": cpf,
            "telefone": telefone
        }
        
        # Insere no repositório
        self.repo.add_user(usuario)
        
        # Limpa os campos
        self.__limpar_campos()
        
        # Atualiza a lista
        self.update_list()
        
        messagebox.showinfo("Sucesso", f"Usuário {nome} cadastrado com sucesso!")
    
    def __limpar_campos(self):
        """Limpa todos os campos de entrada"""
        self.entry_nome.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_cpf.delete(0, tk.END)
        self.entry_telefone.delete(0, tk.END)
    
    def exclude_user(self):
        """Remove o usuário selecionado na Listbox"""
        try:
            index = self.listbox_usuarios.curselection()[0]
            usuario = self.repo.get_users()[index]
            
            # Confirmação antes de deletar
            if messagebox.askyesno("Confirmar", f"Deseja realmente excluir {usuario['nome']}?"):
                self.repo.delete_user(index)
                self.update_list()
                messagebox.showinfo("Sucesso", "Usuário excluído com sucesso!")
        except IndexError:
            messagebox.showwarning("Aviso", "Selecione um usuário para excluir!")
    
    def update_list(self):
        """Atualiza a exibição da lista de usuários"""
        self.listbox_usuarios.delete(0, tk.END)
        
        usuarios = self.repo.get_users()
        for usuario in usuarios:
            # Formata a exibição
            texto = f"{usuario['nome']} | {usuario['email']} | {usuario['cpf']} | {usuario['telefone']}"
            self.listbox_usuarios.insert(tk.END, texto)

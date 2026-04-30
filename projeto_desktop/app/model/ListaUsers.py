class UserRepo:
    def __init__(self):
        self.list_users = []
    
    def add_user(self, user: dict):
        """Adiciona um novo usuário no início da lista"""
        self.list_users.insert(0, user)
    
    def delete_user(self, index: int):
        """Remove um usuário pelo índice"""
        if 0 <= index < len(self.list_users):
            self.list_users.pop(index)
    
    def get_users(self):
        """Retorna a lista atual de usuários"""
        return self.list_users


# Instância global do repositório
repo = UserRepo()

# Gerenciador de Usuários - Desktop

Aplicação de desktop desenvolvida com **Tkinter** para cadastro e gerenciamento de usuários.

## Estrutura do Projeto

```
app/
├── README.MD
├── model/
│   └── ListaUsers.py      # Repositório de usuários em memória
└── view/
    ├── AppTkinter.py      # Janela principal da aplicação
    └── Campos_Aplicativo.py # Interface gráfica e widgets
```

## Funcionalidades

- ✅ **Cadastrar usuários** com nome, e-mail, CPF e telefone
- ✅ **Exibir lista** de usuários cadastrados em Listbox
- ✅ **Remover usuários** selecionados da lista
- ✅ **Validação** de campos vazios
- ✅ **Interface** simples e intuitiva com tkinter

## Como Executar

```bash
python main.py
```

## Camadas da Aplicação

### Model (model/ListaUsers.py)
- **Classe `UserRepo`**: Repositório responsável por armazenar usuários em memória
  - `add_user(user: dict)`: Adiciona usuário no início da lista
  - `delete_user(index: int)`: Remove usuário pelo índice
  - `get_users()`: Retorna lista de usuários
  - `repo`: Instância global do repositório

### View (view/)
- **AppTkinter.py**: Classe principal que herda de `tk.Tk`
  - Configura a janela principal
  - Define estilos de fonte
  - Instancia a interface de campos

- **Campos_Aplicativo.py**: Implementa toda a interface gráfica
  - Campos de entrada: Nome, E-mail, CPF, Telefone
  - Listbox para exibição de usuários
  - Botões: Cadastrar, Limpar Campos, Excluir Selecionado
  - Métodos:
    - `__cadastrar()`: Captura dados e cadastra usuário
    - `exclude_user()`: Remove usuário selecionado
    - `update_list()`: Atualiza exibição da lista
    - `__limpar_campos()`: Limpa campos de entrada

## Armazenamento de Dados

Os dados são armazenados **apenas na memória** enquanto a aplicação estiver aberta.
- ❌ Sem persistência em banco de dados
- ❌ Sem persistência em arquivo
- ✅ Dados perdidos ao fechar a aplicação

## Requisitos

- Python 3.x
- tkinter (incluído por padrão no Python)

## Autor

Desenvolvido para gerenciamento básico de usuários em desktop.

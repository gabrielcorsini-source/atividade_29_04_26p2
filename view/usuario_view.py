class UsuarioView:

    def mostrar_menu(self):
        print("\n" + "="*30)
        print("        MENU USUÁRIO")
        print("="*30)
        print("[1] Criar usuário")
        print("[2] Listar usuários")
        print("[0] Sair")
        print("="*30)

    def obter_dados_usuario(self):
        print("\n--- Cadastro de Usuário ---")
        nome = input("Nome  : ")
        email = input("Email : ")
        print("-"*30)
        return nome, email

    def mostrar_usuarios(self, usuarios):
        print("\n" + "="*40)
        print("         LISTA DE USUÁRIOS")
        print("="*40)

        if not usuarios:
            print("Nenhum usuário cadastrado.")
        else:
            for u in usuarios:
                print(f"ID: {u.id}")
                print(f"Nome : {u.nome}")
                print(f"Email: {u.email}")
                print("-"*40)

        print("="*40)

    def mostrar_mensagem(self, mensagem):
        print("\n>> " + mensagem + "\n")
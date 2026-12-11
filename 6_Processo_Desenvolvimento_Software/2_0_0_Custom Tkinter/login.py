# Intalar a seguinte biblioteca
# pip install customtkinter
# pip install pillow

# importando a biblioteca customtkinter definindo um ALIAS  
import customtkinter as ctk
from PIL import Image
import menu_principal

def main():

    EMAIL = "senai@senai.com.br"
    SENHA = "123"

    def valida_login():
        email_digitado = email.get()
        senha_digitada = senha.get()

        if EMAIL == email_digitado and SENHA == senha_digitada:
            status_login.configure(text="Login Efetuado com Sucesso!", text_color="green", font=("Roboto", 15, "bold"))
            botao.configure(state="disabled")
            #janela.after(600, ir_para_menu)
            janela.destroy()
            menu_principal.main()
        else:
            status_login.configure(text="Login e/ou Senha Inválidos!", text_color="red", font=("Roboto", 15, "bold"))

    # Definindo o tema da aparência da janela (light, dark ou system)
    ctk.set_appearance_mode("dark")

    # Definindo a cor padrão dos elementos
    ctk.set_default_color_theme("blue")

    # Criando a janela (interfaca gráfica principal)
    janela = ctk.CTk()

    # Definindo as dimensões da janelaem pixels
    janela.geometry("400x550") # 400=largura | 400=altura

    # bloqueia a maximização da janela
    janela.resizable(False,False)

    # Definindo um titulo para a janela
    janela.title("Login do Sistema")

    # Aqui fica os elementos da janela

    # Inserindo meu primeiro titulo
    titulo = ctk.CTkLabel(janela, text="Bem Vindo ao Sistema!", font=("Roboto", 21, "bold"))
    titulo.pack(pady=40)

    # Inserindo a Imagem
    imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250, 130))

    # Inserindo a imagem na janela
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    # Criando input para o e-mail
    email = ctk.CTkEntry(janela, placeholder_text="Digite seu e-mail", width=300, height=40)
    email.pack(pady=10)

    # Criando input para a senha
    senha = ctk.CTkEntry(janela, placeholder_text="Digite seu senha", show="*", width=300, height=40)
    senha.pack(pady=10)

    # Criando o botão de logar
    botao = ctk.CTkButton(janela, text="ACESSAR", font=("Roboto", 15, "bold"), width=150, height=35, command=valida_login)
    botao.pack(pady=20)

    # Criando um campo que mostrará o status de login
    status_login = ctk.CTkLabel(janela, text="")
    status_login.pack(pady=10)

    # Aqui acaba os elementos da janela

    # Compila o objeto da janela
    janela.mainloop()
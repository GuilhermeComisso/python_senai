# importando a biblioteca customtkinter definindo um ALIAS  
import customtkinter as ctk
import calculadora
import cotacao_frete

def main():

    # Definindo o tema da aparência da janela (light, dark ou system)
    ctk.set_appearance_mode("dark")

    # Definindo a cor padrão dos elementos
    ctk.set_default_color_theme("blue")

    # Criando a janela (interfaca gráfica principal)
    janela = ctk.CTk()

    # Definindo as dimensões da janelaem pixels
    janela.geometry("400x450") # 400=largura | 400=altura

    # bloqueia a maximização da janela
    janela.resizable(False,False)

    # Definindo um titulo para a janela
    janela.title("Menu do Sistema")

    # Aqui fica os elementos da janela

    # Inserindo meu primeiro titulo
    titulo = ctk.CTkLabel(janela, text="COTA FRETE", text_color="#0084FF", font=("Roboto", 48, "bold"))
    titulo.pack(pady=20)

    # Inserindo titulo principal
    sub_titulo = ctk.CTkLabel(janela, text="MENU PRINCIPAL", font=("Roboto", 28, "bold"))
    sub_titulo.pack(pady=20)

    # Criando o botão de COTAÇÃO DE FRETE
    botao = ctk.CTkButton(janela, text="COTAÇÃO DE FRETE", font=("Roboto", 18, "bold"), width=350, height=50, command=abre_cotacao_frete)
    botao.pack(pady=20)

    # Criando o botão de CALCULADORA
    botao = ctk.CTkButton(janela, text="CALCULADORA", font=("Roboto", 18, "bold"), width=350, height=50, command=abre_calculadora)
    botao.pack(pady=20)

    # Criando o botão de SAIR
    botao = ctk.CTkButton(janela, text="SAIR", font=("Roboto", 18, "bold"), width=200, height=50, fg_color="#FF0000", command=lambda:fecha_janela(janela))
    botao.pack(pady=20)

    # Aqui acaba os elementos da janela

    # Compila o objeto da janela
    janela.mainloop()

def fecha_janela(janela):
    janela.destroy()

def abre_calculadora():
    calculadora.main()

def abre_cotacao_frete():
    cotacao_frete.main()
import customtkinter as ctk
import re
from PIL import Image

# Definir tema da aparência da janela (light, dark ou system)
ctk.set_appearance_mode("dark")

# Definindo a cor padrão dos elementos
ctk.set_default_color_theme("blue")

# Criando a janela (interface gráfica principal)
janela = ctk.CTk()

# Aumentamos a altura (de 520 para 565) para acomodar o botão de voltar ao menu no topo
janela.geometry("320x565")

# Bloqueia o maximizar da janela
janela.resizable(False, False)

# Definindo o título da janela
janela.title("Calculadora")

# Carregando a imagem para exibir ao lado do título "Calculadora"
imagem_pil = Image.open("icone_calc.png")  # ajuste o caminho/nome se necessário
icone_ctk = ctk.CTkImage(light_image=imagem_pil, dark_image=imagem_pil, size=(28, 28))

# --- FUNÇÕES DA CALCULADORA ---

expressao = ""


def voltar_menu_principal():
    # Se a calculadora for uma janela secundária (CTkToplevel) e o menu for a principal:
    # janela.destroy()

    # Se o menu for uma função/tela separada:
    # janela.withdraw()  # ou janela.destroy()
    # abrir_menu_principal()

    print("Voltando ao menu principal...")


def clicar_botao(valor):
    global expressao
    expressao += str(valor)
    visor.delete(0, "end")
    visor.insert(0, expressao)


def limpar_visor():
    global expressao
    expressao = ""
    visor.delete(0, "end")
    status_erro.configure(text="")


def calcular_porcentagem():
    global expressao
    if not expressao:
        return
    try:
        # Procura o último número digitado na expressão (ex: em "200+10", pega o "10")
        match = re.search(r"(\d+\.?\d*)$", expressao)
        if match:
            numero_atual = float(match.group(1))
            inicio_numero = match.start(1)
            prefixo = expressao[:inicio_numero]

            # Se houver um número e um operador antes (ex: 200 + 10%), calcula 10% de 200
            if prefixo and prefixo[-1] in "+-":
                base = float(eval(prefixo[:-1]))
                valor_percentual = base * (numero_atual / 100)
            else:
                # Caso contrário (ex: 50% ou 200 * 10%), apenas divide por 100
                valor_percentual = numero_atual / 100

            # Formata para evitar ".0" desnecessário em números inteiros
            valor_str = f"{valor_percentual:g}"
            expressao = prefixo + valor_str
            visor.delete(0, "end")
            visor.insert(0, expressao)
            status_erro.configure(text="")
    except Exception:
        status_erro.configure(text="Erro ao calcular %", text_color="#FF5555")


def calcular():
    global expressao
    try:
        resultado = str(eval(expressao))
        visor.delete(0, "end")
        visor.insert(0, resultado)
        expressao = resultado
        status_erro.configure(text="")
    except Exception:
        status_erro.configure(text="Erro na operação!", text_color="#FF5555")
        expressao = ""


# --- ELEMENTOS DA JANELA ---

titulo = ctk.CTkLabel(
    janela,
    text="Calculadora",
    image=icone_ctk,
    compound="left",
    padx=6,
    font=("Roboto", 20, "bold"),
)
titulo.pack(pady=(5, 5))

visor = ctk.CTkEntry(
    janela,
    placeholder_text="0",
    width=280,
    height=55,
    font=("Roboto", 24, "bold"),
    justify="right",
)
visor.pack(pady=10)

status_erro = ctk.CTkLabel(janela, text="", font=("Roboto", 12))
status_erro.pack(pady=(0, 5))

frame_botoes = ctk.CTkFrame(janela, fg_color="transparent")
frame_botoes.pack(pady=5)

# Teclado reorganizado em 5 linhas com "%" e "."
botoes = [
    ("C", 0, 0),
    ("%", 0, 1),
    ("/", 0, 2),
    ("*", 0, 3),
    ("7", 1, 0),
    ("8", 1, 1),
    ("9", 1, 2),
    ("-", 1, 3),
    ("4", 2, 0),
    ("5", 2, 1),
    ("6", 2, 2),
    ("+", 2, 3),
    ("1", 3, 0),
    ("2", 3, 1),
    ("3", 3, 2),
    ("=", 3, 3),
    ("0", 4, 0),
    (".", 4, 1),
]

for texto, linha, coluna in botoes:
    if texto == "=":
        acao = calcular
        cor = "#2E7D32"
        hover = "#1B5E20"
    elif texto == "C":
        acao = limpar_visor
        cor = "#C62828"
        hover = "#8E0000"
    elif texto == "%":
        acao = calcular_porcentagem
        cor = "#1F6AA5"
        hover = "#144870"
    elif texto in ["/", "*", "-", "+"]:
        acao = lambda t=texto: clicar_botao(t)
        cor = "#1F6AA5"
        hover = "#144870"
    else:
        acao = lambda t=texto: clicar_botao(t)
        cor = "#333333"
        hover = "#4D4D4D"

    botao = ctk.CTkButton(
        frame_botoes,
        text=texto,
        width=62,
        height=55,
        font=("Roboto", 18, "bold"),
        fg_color=cor,
        hover_color=hover,
        command=acao,
    )

    # Faz o botão "=" ocupar 2 linhas de altura e o "0" ocupar 2 colunas de largura
    if texto == "=":
        botao.configure(height=118)
        botao.grid(row=linha, column=coluna, rowspan=2, padx=4, pady=4)
    elif texto == "0":
        botao.configure(width=132)
        botao.grid(row=linha, column=coluna, columnspan=2, padx=4, pady=4)
    elif texto == ".":
        botao.grid(row=linha, column=2, padx=4, pady=4)
    else:
        botao.grid(row=linha, column=coluna, padx=4, pady=4)

down_frame = ctk.CTkFrame(janela, fg_color="transparent")
down_frame.pack(fill="x", padx=20, pady=(12, 0))

btn_menu = ctk.CTkButton(
    down_frame,
    text="← Retornar Menu Principal",
    width=120,
    height=28,
    font=("Roboto", 12, "bold"),
    fg_color="#FF0000",
    hover_color="#CD0000",
    text_color="#FFFFFF",
    command=voltar_menu_principal,
)
btn_menu.pack(anchor="w")

janela.mainloop()
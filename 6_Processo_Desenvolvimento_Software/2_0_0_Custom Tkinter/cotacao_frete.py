# Instalar as seguintes bibliotecas
# pip install customtkinter
# pip install pillow

import customtkinter as ctk
from PIL import Image


def main():
    # Criando a janela secundária (para abrir a partir do Menu Principal)
    janela = ctk.CTkToplevel()

    # Definindo as dimensões da janela em pixels (Largura x Altura)
    janela.geometry("820x960")

    # Bloqueia o maximizar da janela
    janela.resizable(False, False)

    # Definindo um título para a janela
    janela.title("Cotação de Frete")

    # Parâmetros do código original:
    # {opcao: (aeroporto, distancia)}
    AEROPORTOS = {
        1: ("CONGONHAS/SP", 102),
        2: ("GUARULHOS/SP", 112),
        3: ("CAMPO DE MARTE/SP", 98),
        4: ("PINTO MARTINS/CE", 2922),
        5: ("EDUARDO GOMES/AM", 6294),
    }

    # {tipo_embalagem: (nome_embalagem, fator_f)}
    EMBALAGENS = {
        1: ("Caixa de Papelão", 0.015),
        2: ("Caixa Container", 0.026),
    }

    FATOR_CUBAGEM = 166.67

    def parse_numero(texto: str) -> float:
        """Converte texto com vírgula ou ponto em float."""
        limpo = texto.strip().replace(",", ".")
        return float(limpo)

    def formatar_moeda_br(valor: float) -> str:
        """Formata um número float no padrão brasileiro R$ 1.234,56."""
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    def calcula_frete(distancia: int, tipo_embalagem: int, y: float, x: float, z: float, w: float) -> float:
        """Mesma lógica de cálculo de frete do código original."""
        match tipo_embalagem:
            case 1:
                # Fator Calculo caixa de papelão
                f = 0.015
            case 2:
                # Fator Calculo container
                f = 0.026
            case _:
                raise ValueError("Tipo de embalagem inválido")

        cubagem = y * x * z * FATOR_CUBAGEM

        if cubagem >= w:
            peso_real = cubagem
        else:
            peso_real = w

        formula = peso_real * distancia * f
        return round(formula, 2)

    def calcular_frete_gui():
        """Valida entradas da tela, calcula o frete e exibe apenas destino e valor final."""
        opcao = radio_var.get()
        if opcao not in AEROPORTOS:
            lbl_resultado.configure(
                text="Selecione um aeroporto de destino antes de calcular.",
                text_color="#FF6B6B",
            )
            return

        tipo_embalagem = embalagem_var.get()
        if tipo_embalagem not in EMBALAGENS:
            lbl_resultado.configure(
                text="Selecione um tipo de caixa/embalagem antes de calcular.",
                text_color="#FF6B6B",
            )
            return

        try:
            y = parse_numero(altura.get())      # Digite a altura em MTS
            x = parse_numero(largura.get())     # Digite a largura em MTS
            z = parse_numero(prof.get())        # Digite a profundidade em MTS
            w = parse_numero(peso.get())        # Digite o peso em KG
        except ValueError:
            lbl_resultado.configure(
                text="Preencha altura, largura, profundidade e peso com números válidos.",
                text_color="#FF6B6B",
            )
            return

        if y <= 0 or x <= 0 or z <= 0 or w <= 0:
            lbl_resultado.configure(
                text="Todos os valores de dimensões e peso devem ser maiores que zero.",
                text_color="#FF6B6B",
            )
            return

        aeroporto, distancia = AEROPORTOS[opcao]
        valor_frete = calcula_frete(distancia, tipo_embalagem, y, x, z, w)

        texto_final = (
            f"Destino: {aeroporto}\n"
            f"Valor Final: {formatar_moeda_br(valor_frete)}"
        )

        lbl_resultado.configure(
            text=texto_final,
            text_color="#00FF88",
        )

    def limpar_campos():
        """Limpa todos os campos e o resultado para realizar outro cálculo."""
        radio_var.set(0)
        embalagem_var.set(0)

        for campo in (largura, altura, prof, peso):
            campo.delete(0, "end")

        lbl_resultado.configure(
            text="Preencha os dados e clique em CALCULAR FRETE.",
            text_color="#E0E0E0",
        )

    # ------- TÍTULO E IMAGEM ----------------------------------------------------------
    titulo = ctk.CTkLabel(
        janela,
        text="COTAÇÃO DE FRETE",
        font=("Roboto", 30, "bold"),
        text_color="#00BFFF",
    )
    titulo.pack(pady=10)

    try:
        img_pil = Image.open("icone_ctfrete.png")
        imagem = ctk.CTkImage(light_image=img_pil, dark_image=img_pil, size=(150, 150))
        janela._imagem_ctfrete = imagem  # mantém referência viva na janela
        visualizar = ctk.CTkLabel(janela, image=imagem, text="")
        visualizar.pack(pady=6)
    except FileNotFoundError:
        aviso_img = ctk.CTkLabel(
            janela,
            text="(Imagem 'icone_ctfrete.png' não encontrada na pasta)",
            font=("Arial", 12),
            text_color="#AAAAAA",
        )
        aviso_img.pack(pady=5)

    # ------- FRAME PRINCIPAL ----------------------------------------------------------
    frame = ctk.CTkFrame(janela)
    frame.pack(padx=20, pady=12, fill="x")

    # ------- INICIO - FRAME RADIO BUTTON DESTINO --------------------------------------
    frame_radio_lb = ctk.CTkFrame(frame)
    frame_radio_lb.pack(padx=5, pady=5, fill="x")

    lbl_dest_titulo = ctk.CTkLabel(
        frame_radio_lb,
        text="SELECIONE UM DESTINO",
        font=("Roboto", 17, "bold"),
        text_color="#00BFFF",
    )
    lbl_dest_titulo.pack(pady=8)

    frame_radio = ctk.CTkFrame(frame, fg_color="transparent")
    frame_radio.pack(padx=5, pady=8, fill="x")

    radio_var = ctk.IntVar(master=janela, value=0)

    for opcao_id, (nome_aeroporto, _) in AEROPORTOS.items():
        rb = ctk.CTkRadioButton(
            frame_radio,
            text=nome_aeroporto,
            variable=radio_var,
            value=opcao_id,
        )
        rb.pack(side="left", padx=8, expand=True)

    # ------- FIM - FRAME RADIO BUTTON DESTINO -----------------------------------------

    # ------- INICIO - FRAME RADIO BUTTON EMBALAGEM ------------------------------------
    frame_emb_lb = ctk.CTkFrame(frame)
    frame_emb_lb.pack(padx=5, pady=(10, 5), fill="x")

    lbl_emb_titulo = ctk.CTkLabel(
        frame_emb_lb,
        text="SELECIONE O TIPO DE EMBALAGEM",
        font=("Roboto", 17, "bold"),
        text_color="#00BFFF",
    )
    lbl_emb_titulo.pack(pady=8)

    frame_emb = ctk.CTkFrame(frame, fg_color="transparent")
    frame_emb.pack(padx=5, pady=8, fill="x")

    embalagem_var = ctk.IntVar(master=janela, value=0)

    for emb_id, (nome_embalagem, _) in EMBALAGENS.items():
        rb_emb = ctk.CTkRadioButton(
            frame_emb,
            text=nome_embalagem,
            variable=embalagem_var,
            value=emb_id,
        )
        rb_emb.pack(side="left", padx=20, expand=True)

    # ------- FIM - FRAME RADIO BUTTON EMBALAGEM ---------------------------------------

    # ------- INICIO - FRAME DIMENSÕES -------------------------------------------------
    frame_label_2 = ctk.CTkFrame(frame)
    frame_label_2.pack(padx=5, pady=(12, 5), fill="x")

    lbl_dim_titulo = ctk.CTkLabel(
        frame_label_2,
        text="ESCOLHA AS DIMENSÕES",
        font=("Roboto", 17, "bold"),
        text_color="#00BFFF",
    )
    lbl_dim_titulo.pack(pady=8)

    inputs_frame = ctk.CTkFrame(frame, fg_color="transparent")
    inputs_frame.pack(padx=5, pady=5, fill="x")

    # Largura (x)
    campo_largura = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_largura.pack(side="left", padx=5, expand=True, fill="x")
    txt_largura = ctk.CTkLabel(campo_largura, text="Digite a largura em MTS", font=("Arial", 13, "bold"))
    txt_largura.pack(anchor="w", pady=(5, 5), padx=5)
    largura = ctk.CTkEntry(campo_largura, placeholder_text="0.00", height=35)
    largura.pack(fill="x", padx=5)

    # Altura (y)
    campo_altura = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_altura.pack(side="left", padx=5, expand=True, fill="x")
    txt_altura = ctk.CTkLabel(campo_altura, text="Digite a altura em MTS", font=("Arial", 13, "bold"))
    txt_altura.pack(anchor="w", pady=(5, 5), padx=5)
    altura = ctk.CTkEntry(campo_altura, placeholder_text="0.00", height=35)
    altura.pack(fill="x", padx=5)

    # Profundidade (z)
    campo_prof = ctk.CTkFrame(inputs_frame, fg_color="transparent")
    campo_prof.pack(side="left", padx=5, expand=True, fill="x")
    txt_prof = ctk.CTkLabel(campo_prof, text="Digite a profundidade em MTS", font=("Arial", 13, "bold"))
    txt_prof.pack(anchor="w", pady=(5, 5), padx=5)
    prof = ctk.CTkEntry(campo_prof, placeholder_text="0.00", height=35)
    prof.pack(fill="x", padx=5)

    # ------- FIM - FRAME DIMENSÕES ----------------------------------------------------

    # ------- INICIO - FRAME PESO ------------------------------------------------------
    frame_peso = ctk.CTkFrame(frame)
    frame_peso.pack(padx=5, pady=10, fill="x")

    txt_peso = ctk.CTkLabel(
        frame_peso,
        text="Digite o Peso em KG",
        justify="center",
        anchor="center",
        font=("Arial", 13, "bold"),
    )
    txt_peso.pack(pady=(8, 5))

    peso = ctk.CTkEntry(
        frame_peso,
        placeholder_text="0.00",
        justify="center",
        width=400,
        height=46,
        font=("Arial", 30, "bold"),
    )
    peso.pack(pady=(0, 10))

    # ------- FIM - FRAME PESO ---------------------------------------------------------

    # ------- BOTÕES DE AÇÃO -----------------------------------------------------------
    botoes_frame = ctk.CTkFrame(frame, fg_color="transparent")
    botoes_frame.pack(padx=10, pady=(5, 10), fill="x")

    btn_calcular = ctk.CTkButton(
        botoes_frame,
        text="CALCULAR FRETE",
        height=42,
        font=("Roboto", 15, "bold"),
        fg_color="#0088CC",
        hover_color="#006699",
        command=calcular_frete_gui,
    )
    btn_calcular.pack(side="left", padx=(0, 6), expand=True, fill="x")

    btn_novo_calculo = ctk.CTkButton(
        botoes_frame,
        text="BORA FAZER OUTRO CÁLCULO",
        height=42,
        font=("Roboto", 14, "bold"),
        fg_color="#2E8B57",
        hover_color="#236B43",
        command=limpar_campos,
    )
    btn_novo_calculo.pack(side="left", padx=(6, 0), expand=True, fill="x")

    # ------- INICIO - FRAME RESULTADO FINAL -------------------------------------------
    frame_result = ctk.CTkFrame(frame)
    frame_result.pack(padx=5, pady=(5, 10), fill="x")

    txt_result_titulo = ctk.CTkLabel(
        frame_result,
        text="RESULTADO DA COTAÇÃO",
        font=("Roboto", 16, "bold"),
        text_color="#00BFFF",
    )
    txt_result_titulo.pack(pady=(8, 4))

    lbl_resultado = ctk.CTkLabel(
        frame_result,
        text="Preencha os dados e clique em CALCULAR FRETE.",
        justify="center",
        font=("Arial", 15, "bold"),
        text_color="#E0E0E0",
        wraplength=740,
    )
    lbl_resultado.pack(pady=(4, 12), padx=10)

    # ------- FIM - FRAME RESULTADO FINAL ----------------------------------------------

    # ------- RODAPÉ / MENU PRINCIPAL --------------------------------------------------
    down_frame = ctk.CTkFrame(janela, fg_color="transparent")
    down_frame.pack(fill="x", padx=20, pady=(4, 12))
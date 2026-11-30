"""Desenha o diagrama do manual da gaveta de dinheiro (#135).

Esta é a única imagem do manual que **não** é print: a parte física da gaveta não tem
tela para fotografar — cabo, porta DK, pulso e chave moram no balcão, não no sistema. O
desenho é o que liga as funções do BeeFood à impressora e à gaveta numa olhada, e ele
mora aqui em código para poder ser refeito e corrigido como qualquer outra imagem.

Saída: `imagens-tratadas/01-como-funciona.png` (2160 px de largura, como as capturas).

    python3 diagrama.py
"""
from __future__ import annotations

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
OUT = AQUI / "imagens-tratadas"
OUT.mkdir(parents=True, exist_ok=True)

L, A = 2160, 1300

VERDE = (22, 150, 78)
VERDE_FUNDO = (236, 248, 241)
VERDE_BORDA = (176, 221, 195)
AMBAR = (164, 105, 10)
AMBAR_FUNDO = (254, 247, 230)
AMBAR_BORDA = (240, 215, 160)
TINTA = (38, 48, 64)
FRACO = (113, 126, 145)
BORDA = (210, 217, 227)
CHAPA = (233, 237, 243)
CHAPA_ESCURA = (205, 212, 222)
BRANCO = (255, 255, 255)
FUNDO = (250, 251, 252)

FAMILIA = {
    "bold": ("/usr/share/fonts/truetype/macos/Inter-Bold.ttf",
             "/usr/share/fonts/truetype/croscore/Arimo-Bold.ttf"),
    "medium": ("/usr/share/fonts/truetype/macos/Inter-Medium.ttf",
               "/usr/share/fonts/truetype/croscore/Arimo-Bold.ttf"),
    "regular": ("/usr/share/fonts/truetype/macos/Inter-Regular.ttf",
                "/usr/share/fonts/truetype/croscore/Arimo-Regular.ttf"),
}


def fonte(peso: str, tamanho: int) -> ImageFont.FreeTypeFont:
    for caminho in FAMILIA[peso]:
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, tamanho)
    raise RuntimeError(f"nenhuma fonte {peso} encontrada")


def texto(d, xy, conteudo, peso="regular", tamanho=32, cor=TINTA, ancora="la"):
    d.text(xy, conteudo, font=fonte(peso, tamanho), fill=cor, anchor=ancora)


def cartao(d, caixa, fundo=BRANCO, borda=BORDA, raio=26, largura=3):
    d.rounded_rectangle(caixa, radius=raio, fill=fundo, outline=borda, width=largura)


def etiqueta(d, cx, cy, numero, r=34):
    """A mesma etiqueta verde numerada das capturas anotadas, para o leitor reconhecer."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERDE)
    texto(d, (cx, cy + 1), str(numero), "bold", 38, BRANCO, "mm")


def seta(d, p0, p1, cor=VERDE, largura=9, ponta=30):
    d.line([p0, p1], fill=cor, width=largura)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for lado in (0.42, -0.42):
        d.line(
            [p1, (p1[0] - ponta * math.cos(ang - lado), p1[1] - ponta * math.sin(ang - lado))],
            fill=cor, width=largura,
        )


def tracejada(d, y, x0, x1, cor, largura=5, passo=34, risco=18):
    x = x0
    while x < x1:
        d.line([(x, y), (min(x + risco, x1), y)], fill=cor, width=largura)
        x += passo


def impressora(d, x, y):
    """Impressora térmica de cupom, de frente, com a entrada DK à vista.

    O que o desenho precisa dizer é só isto: a gaveta não encosta no computador, ela
    pendura na impressora — e por uma entrada que não é a USB nem a de rede.
    """
    # corpo
    d.rounded_rectangle([x, y + 86, x + 400, y + 320], radius=26, fill=CHAPA,
                        outline=CHAPA_ESCURA, width=4)
    # tampa de cima, onde a bobina entra
    d.rounded_rectangle([x + 22, y + 42, x + 378, y + 140], radius=22, fill=BRANCO,
                        outline=CHAPA_ESCURA, width=4)
    # fenda do papel
    d.rounded_rectangle([x + 70, y + 76, x + 330, y + 96], radius=10, fill=CHAPA_ESCURA)
    # luzinha de ligada
    d.ellipse([x + 60, y + 196, x + 86, y + 222], fill=VERDE)
    texto(d, (x + 102, y + 196), "ligada", "medium", 26, FRACO)
    # entrada DK, na traseira: um conector de telefone, não USB
    d.rounded_rectangle([x + 300, y + 236, x + 372, y + 290], radius=8, fill=(70, 80, 96))
    d.rounded_rectangle([x + 318, y + 248, x + 354, y + 278], radius=4, fill=(150, 160, 176))
    texto(d, (x + 336, y + 310), "DK", "bold", 30, TINTA, "ma")


def fechadura(d, cx, cy):
    """Buraco de chave: círculo com a fenda saindo por baixo.

    Desenhado assim porque a primeira versão — círculo com um traço dentro — lia como
    ícone de ligar/desligar, e a chave da gaveta é justamente o primeiro item da lista de
    verificação quando ela não abre.
    """
    metal = (70, 80, 96)
    d.ellipse([cx - 19, cy - 19, cx + 19, cy + 19], fill=BRANCO, outline=metal, width=4)
    d.ellipse([cx - 7, cy - 10, cx + 7, cy + 4], fill=metal)
    d.polygon([(cx - 5, cy + 1), (cx + 5, cy + 1), (cx + 3, cy + 13), (cx - 3, cy + 13)],
              fill=metal)


def gaveta(d, x, y):
    """Gaveta de dinheiro entreaberta: a caixa atrás, a bandeja vindo para a frente.

    A bandeja em perspectiva é o que faz o desenho ser lido como *gaveta aberta* — caixa
    fechada com divisões em cima parecia funil nas primeiras versões.
    """
    # a carcaça, que é o que fica preso embaixo do balcão
    d.rounded_rectangle([x + 30, y, x + 370, y + 150], radius=14, fill=(96, 106, 124))
    d.rounded_rectangle([x + 52, y + 16, x + 348, y + 92], radius=10, fill=(70, 80, 96))

    # a bandeja, vindo para a frente, por cima da carcaça
    bandeja = [(x + 14, y + 110), (x + 386, y + 110), (x + 412, y + 258), (x - 12, y + 258)]
    d.polygon(bandeja, fill=BRANCO)
    d.line(bandeja + [bandeja[0]], fill=CHAPA_ESCURA, width=4, joint="curve")
    for i in range(4):
        topo_e = x + 34 + i * 85
        base_e = x + 10 + i * 98
        d.polygon(
            [(topo_e, y + 126), (topo_e + 76, y + 126), (base_e + 86, y + 240), (base_e, y + 240)],
            fill=VERDE_FUNDO, outline=VERDE_BORDA,
        )
    # frente da bandeja: puxador e fechadura
    frente = [(x - 12, y + 258), (x + 412, y + 258), (x + 412, y + 318), (x - 12, y + 318)]
    d.polygon(frente, fill=CHAPA, outline=CHAPA_ESCURA)
    d.rounded_rectangle([x + 120, y + 278, x + 232, y + 298], radius=10, fill=CHAPA_ESCURA)
    fechadura(d, x + 319, y + 286)
    texto(d, (x + 200, y + 342), "chave destravada", "medium", 26, FRACO, "ma")


def cabo(d, p0, p1):
    """O cabo da gaveta, desenhado pendendo — é um cabo de telefone, e pende mesmo."""
    pontos = []
    for i in range(61):
        t = i / 60
        x = p0[0] + (p1[0] - p0[0]) * t
        y = p0[1] + (p1[1] - p0[1]) * t + math.sin(math.pi * t) * 86
        pontos.append((x, y))
    d.line(pontos, fill=(90, 100, 118), width=9, joint="curve")
    d.ellipse([p0[0] - 10, p0[1] - 10, p0[0] + 10, p0[1] + 10], fill=(70, 80, 96))
    d.ellipse([p1[0] - 10, p1[1] - 10, p1[0] + 10, p1[1] + 10], fill=(70, 80, 96))


def desenhar() -> Path:
    img = Image.new("RGB", (L, A), FUNDO)
    d = ImageDraw.Draw(img)

    texto(d, (70, 56), "Como a gaveta abre", "bold", 62)
    texto(d, (70, 136),
          "O BeeFood manda a ordem, a impressora do caixa dá o pulso, a gaveta destrava. "
          "Nenhum papel é impresso.", "regular", 34, FRACO)

    # ---- 1. o que manda abrir -------------------------------------------------
    cartao(d, [70, 230, 760, 1000])
    etiqueta(d, 132, 292, 1)
    texto(d, (186, 268), "O BeeFood manda abrir", "bold", 38)
    texto(d, (186, 312), "quatro situações, e o teste do cadastro", "regular", 27, FRACO)

    linhas = [
        ("Venda em dinheiro confirmada", "abre sozinho", False),
        ("Fechamento de caixa", "abre sozinho", False),
        ("Sangria e acréscimo no caixa", "abre sozinho", False),
        ("Botão ABRIR GAVETA, na tela Caixa", "pede gerente", True),
        ("Botão TESTAR GAVETA, no cadastro", "pede gerente", True),
    ]
    y = 372
    for rotulo, tag, gerente in linhas:
        cartao(d, [110, y, 720, y + 108], VERDE_FUNDO if not gerente else AMBAR_FUNDO,
               VERDE_BORDA if not gerente else AMBAR_BORDA, 18, 3)
        texto(d, (142, y + 24), rotulo, "medium", 30)
        texto(d, (142, y + 64), tag, "bold", 25, VERDE if not gerente else AMBAR)
        y += 126

    # ---- 2. a impressora ------------------------------------------------------
    cartao(d, [880, 230, 1480, 1000])
    etiqueta(d, 942, 292, 2)
    texto(d, (996, 268), "A impressora recebe", "bold", 38)
    texto(d, (996, 312), "a do caixa, e nenhuma outra", "regular", 27, FRACO)
    impressora(d, 970, 420)
    texto(d, (1180, 846),
          "A ordem chega pelo programa de impressão\n"
          "do computador do caixa. Nada sai em papel.",
          "regular", 28, TINTA, "ma")

    # ---- 3. a gaveta ----------------------------------------------------------
    cartao(d, [1600, 230, 2090, 1000])
    etiqueta(d, 1662, 292, 3)
    texto(d, (1716, 268), "A gaveta destrava", "bold", 38)
    texto(d, (1716, 312), "pelo pulso que vem no cabo", "regular", 27, FRACO)
    gaveta(d, 1656, 440)
    texto(d, (1845, 846), "Quem destrava é a impressora,\nnão o computador.",
          "regular", 28, TINTA, "ma")

    # seta da primeira para a segunda estação
    seta(d, (772, 560), (868, 560))
    texto(d, (820, 512), "ordem", "bold", 26, VERDE, "ma")

    # da segunda para a terceira o caminho é o próprio cabo, saindo da porta DK
    cabo(d, (1352, 686), (1654, 620))
    texto(d, (1538, 548), "pulso", "bold", 26, VERDE, "ma")

    # ---- o que não existe -----------------------------------------------------
    cartao(d, [70, 1040, 2090, 1240], AMBAR_FUNDO, AMBAR_BORDA, 24, 3)
    tracejada(d, 1098, 150, 700, AMBAR)
    seta(d, (200, 1098), (152, 1098), AMBAR, 6, 22)
    texto(d, (760, 1072),
          "Não existe caminho de volta.", "bold", 34, AMBAR)
    texto(d, (760, 1124),
          "O sistema avisa “Comando enviado para a gaveta” — nunca “gaveta aberta”, porque\n"
          "ninguém lê o retorno do cabo. Quem confere se destravou é você, olhando.",
          "regular", 29, TINTA)

    destino = OUT / "01-como-funciona.png"
    img.save(destino)
    print("desenho:", destino.name, img.size)
    return destino


if __name__ == "__main__":
    desenhar()

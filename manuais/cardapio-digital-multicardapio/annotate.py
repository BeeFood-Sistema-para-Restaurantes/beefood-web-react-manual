"""Setas e montagem do #139 — mais de um cardápio no cardápio digital.

Duas máquinas:

* `annotate()` — a de sempre: recorta a pura, redimensiona e desenha seta verde com
  número, como nos outros manuais.
* `montar()` — junta o computador e o celular **na mesma imagem**, que foi o pedido do
  dono para as telas do cliente. Cada painel é recortado e redimensionado antes, e as
  setas são desenhadas já na montagem, para que o número tenha o mesmo tamanho dos dois
  lados.

Coordenada de seta é sempre em **pixel da pura** do painel a que ela pertence; a
montagem converte. Rodar duas vezes tem de dar os mesmos bytes.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
PURAS = AQUI / "imagens-puras"
TRATADAS = AQUI / "imagens-tratadas"
TRATADAS.mkdir(parents=True, exist_ok=True)

VERDE = (22, 140, 72)
BRANCO = (255, 255, 255)
FUNDO = (244, 244, 245)
BORDA = (214, 214, 219)
TINTA = (63, 63, 70)
LEGENDA_H = 46


def fonte(tamanho: int):
    for caminho in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if Path(caminho).exists():
            return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default()


def seta(d: ImageDraw.ImageDraw, ax: float, ay: float, bx: float, by: float, w: int):
    """Linha de (bx,by) até (ax,ay), com ponta em (ax,ay)."""
    d.line([(bx, by), (ax, ay)], fill=VERDE, width=w)
    import math

    ang = math.atan2(ay - by, ax - bx)
    tam = max(10, w * 4)
    for lado in (0.5, -0.5):
        d.line(
            [(ax, ay), (ax - tam * math.cos(ang - lado), ay - tam * math.sin(ang - lado))],
            fill=VERDE,
            width=w,
        )


def etiqueta(d: ImageDraw.ImageDraw, num: int, x: float, y: float, r: int, fnt):
    d.ellipse([x - r, y - r, x + r, y + r], fill=VERDE, outline=BRANCO, width=max(2, r // 7))
    texto = str(num)
    caixa = d.textbbox((0, 0), texto, font=fnt)
    d.text(
        (x - (caixa[2] - caixa[0]) / 2 - caixa[0], y - (caixa[3] - caixa[1]) / 2 - caixa[1]),
        texto,
        font=fnt,
        fill=BRANCO,
    )


def painel(arquivo: str, corte: tuple[int, int, int, int], escala: float) -> Image.Image:
    img = Image.open(PURAS / arquivo).convert("RGB").crop(corte)
    largura = round(img.size[0] * escala)
    altura = round(img.size[1] * escala)
    return img.resize((largura, altura), Image.LANCZOS)


def desenhar(img: Image.Image, marcadores, corte, escala, deslocamento, r: int, w: int):
    """Desenha as setas de um painel já posicionado na montagem."""
    d = ImageDraw.Draw(img)
    fnt = fonte(int(r * 1.3))
    dx, dy = deslocamento
    x0, y0 = corte[0], corte[1]
    for num, ax, ay, bx, by in marcadores:
        pa = ((ax - x0) * escala + dx, (ay - y0) * escala + dy)
        pb = ((bx - x0) * escala + dx, (by - y0) * escala + dy)
        seta(d, pa[0], pa[1], pb[0], pb[1], w)
        etiqueta(d, num, pb[0], pb[1], r, fnt)


def annotate(arquivo: str, marcadores, corte=None, escala=1.0, margem_dir=0, saida=None):
    """Uma captura só, com setas — o padrão dos outros manuais."""
    corte = corte or (0, 0, *Image.open(PURAS / arquivo).size)
    img = painel(arquivo, corte, escala)
    if margem_dir:
        tela = Image.new("RGB", (img.size[0] + margem_dir, img.size[1]), BRANCO)
        tela.paste(img, (0, 0))
        img = tela
    r = max(14, round(img.size[0] * 0.0135))
    desenhar(img, marcadores, corte, escala, (0, 0), r, max(3, round(img.size[0] * 0.0022)))
    nome = saida or arquivo
    img.save(TRATADAS / nome)
    print(f"OK {nome} {img.size[0]}x{img.size[1]} ({len(marcadores)} seta(s))")


def montar(saida: str, paineis):
    """Monta os painéis lado a lado, com legenda em cima e as setas por cima de tudo.

    `paineis` é uma lista de dicionários com `arquivo`, `rotulo`, `corte`, `escala` e
    `setas` (coordenadas em pixel da pura daquele painel).
    """
    vao, pad = 26, 22
    imagens = [painel(p["arquivo"], p["corte"], p["escala"]) for p in paineis]
    largura = pad * 2 + sum(i.size[0] for i in imagens) + vao * (len(imagens) - 1)
    altura = pad * 2 + LEGENDA_H + max(i.size[1] for i in imagens)
    tela = Image.new("RGB", (largura, altura), FUNDO)
    d = ImageDraw.Draw(tela)
    fnt_rotulo = fonte(24)

    r = 22
    w = 4
    x = pad
    for img, p in zip(imagens, paineis):
        y = pad + LEGENDA_H
        caixa = d.textbbox((0, 0), p["rotulo"], font=fnt_rotulo)
        d.text((x + (img.size[0] - (caixa[2] - caixa[0])) / 2, pad + 8), p["rotulo"],
               font=fnt_rotulo, fill=TINTA)
        d.rectangle([x - 1, y - 1, x + img.size[0], y + img.size[1]], outline=BORDA, width=1)
        tela.paste(img, (x, y))
        x += img.size[0] + vao

    x = pad
    for img, p in zip(imagens, paineis):
        desenhar(tela, p["setas"], p["corte"], p["escala"], (x, pad + LEGENDA_H), r, w)
        x += img.size[0] + vao

    tela.save(TRATADAS / saida)
    setas = sum(len(p["setas"]) for p in paineis)
    print(f"OK {saida} {tela.size[0]}x{tela.size[1]} ({setas} seta(s))")


# ---------------------------------------------------------------- as três imagens

# 01 — a aba Cardápios do painel. Medidas do `capturar.py medir cardapios`.
annotate(
    "01-painel-aba-cardapios.png",
    [
        (1, 300, 991, 387, 1062),    # menu lateral Cardápios
        (2, 1495, 618, 1300, 618),   # chave Delivery do cardápio adicional
        (3, 1840, 618, 1952, 618),   # chave Presencial do cardápio adicional
        (4, 965, 500, 1100, 440),    # etiqueta Principal, da linha travada
    ],
    corte=(0, 0, 2160, 1120),
    escala=0.62,
)

# 02 e 03 — o cliente, nos dois layouts, com computador e celular na mesma imagem.
# A escala do celular é a que iguala a altura do painel do computador: painel baixo do
# lado de painel alto deixa uma faixa de fundo vazia no meio da imagem.
montar("02-cliente-lista-completa.png", [
    {
        "arquivo": "02-lista-computador.png",
        "rotulo": "No computador",
        "corte": (100, 124, 1560, 945),
        "escala": 0.62,
        "setas": [
            (1, 300, 495, 300, 330),     # os dois logotipos, um de cada cardápio
            (2, 1352, 816, 1130, 816),   # o botão Trocar, na barra Todos os cardápios
            (3, 790, 917, 1010, 917),    # de qual cardápio o setor veio
        ],
    },
    {
        "arquivo": "02-lista-celular.png",
        "rotulo": "No celular",
        "corte": (0, 0, 780, 1270),
        "escala": 0.407,
        "setas": [
            (4, 480, 182, 565, 95),      # os mesmos dois logotipos, no topo
        ],
    },
])

montar("03-cliente-navegacao-setores.png", [
    {
        "arquivo": "03-setores-computador.png",
        "rotulo": "No computador",
        "corte": (100, 124, 1560, 1298),
        "escala": 0.62,
        "setas": [
            (1, 300, 495, 300, 330),     # os dois logotipos, um de cada cardápio
            (2, 330, 915, 530, 915),     # o título Categorias, com a contagem
            (3, 250, 1225, 300, 1090),   # o cardápio de origem, embaixo do cartão
        ],
    },
    {
        "arquivo": "03-setores-celular.png",
        "rotulo": "No celular",
        "corte": (0, 0, 780, 1330),
        "escala": 0.547,
        "setas": [
            (4, 310, 975, 620, 890),     # quantos itens o setor tem
        ],
    },
])

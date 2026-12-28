"""Anota as imagens do manual do Painel de TV (#138).

As puras saem do `capturar.py`, direto da produção — print e nada mais. Recorte, faixa
clara e setas verdes numeradas se montam aqui, em memória, e nada é gravado na pura.
Rodar duas vezes tem de dar os mesmos bytes.

Decisões desta leva:

* **A coordenada é pixel da pura.** As telas do painel saem em 2160x1350 (viewport de
  1440x900 com densidade 1,5) e o `annotate()` converte depois do recorte — mexer no
  recorte não obriga a remedir nada. As caixas vieram do `capturar.py medir`.
* **O editor tem duas colunas**, e a da direita é prévia. Nas etapas TVs e Programação
  as etiquetas moram nessa prévia, em cima do quadriculado vazio, com seta curta e
  horizontal: nenhuma cruza texto.
* **A etapa Publicar entra recortada na coluna da esquerda**, com faixa clara à direita
  para as etiquetas — é o padrão de painel lateral da memória geral, porque ali a
  coluna da direita só tem uma prévia pequena e o que interessa (código, link e botões)
  fica apertado se a imagem inteira for reduzida.
* **A TV no ar entra sem seta** (`passthrough`): é resultado, não tem onde clicar.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

SRC = "imagens-puras"
OUT = "imagens-tratadas"
os.makedirs(OUT, exist_ok=True)

VERDE = (22, 150, 78)
BRANCO = (255, 255, 255)
FAIXA = (250, 250, 250)
A_LINHA = 235
A_ETIQ = 245

FONTES = [
    "/usr/share/fonts/truetype/croscore/Arimo-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def font(sz):
    for caminho in FONTES:
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, sz)
    raise RuntimeError("nenhuma fonte bold encontrada")


def seta(d, x0, y0, x1, y1, w):
    cor = VERDE + (A_LINHA,)
    d.line([(x0, y0), (x1, y1)], fill=cor, width=w)
    ang = math.atan2(y1 - y0, x1 - x0)
    L = w * 4.0
    for s in (0.5, -0.5):
        d.line([(x1, y1), (x1 - L * math.cos(ang - s), y1 - L * math.sin(ang - s))],
               fill=cor, width=w)


def etiqueta(d, cx, cy, r, num, fnt):
    d.ellipse([cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3], fill=BRANCO + (245,))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERDE + (A_ETIQ,))
    t = str(num)
    bb = d.textbbox((0, 0), t, font=fnt)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]),
           t, fill=BRANCO, font=fnt)


def annotate(nome, marcadores=(), saida=None, corte=None, margem=0, escala=1.0,
             margem_dir=0):
    """`marcadores` = (numero, alvo_x, alvo_y, etiqueta_x, etiqueta_y) em pixel da pura.

    `corte` = (x0, y0, x1, y1) na pura. `margem` e `margem_dir` = largura da faixa clara
    à esquerda e à direita, onde cabe a etiqueta cuja coordenada ficou fora do recorte.
    `escala` reduz o recorte antes de desenhar.
    """
    pura = Image.open(os.path.join(SRC, nome)).convert("RGB")
    x0, y0, x1, y1 = corte or (0, 0, pura.size[0], pura.size[1])
    recorte = pura.crop((x0, y0, x1, y1))
    if escala != 1.0:
        recorte = recorte.resize(
            (round(recorte.size[0] * escala), round(recorte.size[1] * escala)),
            Image.LANCZOS,
        )
    base = Image.new("RGB", (recorte.size[0] + margem + margem_dir, recorte.size[1]), FAIXA)
    base.paste(recorte, (margem, 0))

    img = base.convert("RGBA")
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    r = max(14, round(img.size[0] * 0.0135))
    w = max(3, round(img.size[0] * 0.0022))
    fnt = font(int(r * 1.25))
    for (num, ax, ay, bx, by) in marcadores:
        ax, ay = (ax - x0) * escala + margem, (ay - y0) * escala
        bx, by = (bx - x0) * escala + margem, (by - y0) * escala
        ang = math.atan2(ay - by, ax - bx)
        seta(d, bx + (r + 6) * math.cos(ang), by + (r + 6) * math.sin(ang), ax, ay, w)
        etiqueta(d, bx, by, r, num, fnt)
    final = Image.alpha_composite(img, camada).convert("RGB")
    final.save(os.path.join(OUT, saida or nome))
    print("OK", saida or nome, f"{final.size[0]}x{final.size[1]}",
          f"({len(marcadores)} seta(s))")


def passthrough(nome, saida=None, escala=1.0, corte=None):
    """Imagem de contexto: entra sem seta, só recortada e reduzida."""
    pura = Image.open(os.path.join(SRC, nome)).convert("RGB")
    if corte:
        pura = pura.crop(corte)
    if escala != 1.0:
        pura = pura.resize((round(pura.size[0] * escala), round(pura.size[1] * escala)),
                           Image.LANCZOS)
    pura.save(os.path.join(OUT, saida or nome))
    print("OK", saida or nome, f"{pura.size[0]}x{pura.size[1]}", "(contexto)")


# ------------------------------------------------- 1. onde o aplicativo fica

# A busca do topo é o caminho curto: sem ela o cartão é um entre dezenas, no fim da
# categoria Presencial. O recorte corta o rodapé vazio da página.
annotate(
    "01-aplicativos-painel-tv.png",
    [
        (1, 297, 582, 430, 660),    # menu Aplicativos (borda direita da faixa de seleção)
        (2, 1752, 173, 1752, 260),  # campo Buscar aplicativo, com Painel de TV digitado
        (3, 740, 398, 740, 500),    # o cartão Painel de TV
    ],
    corte=(0, 0, 2050, 700),
    escala=0.75,
)

# ------------------------------------------------------- 2. a etapa TVs

# A coluna da direita é o desenho da parede: as etiquetas 2, 3 e 4 moram no
# quadriculado vazio dela, com seta horizontal curta.
annotate(
    "02-etapa-tvs.png",
    [
        (1, 1044, 113, 960, 180),   # barra das cinco etapas (ponta esquerda)
        (2, 1238, 228, 1330, 300),  # contador de TVs, de 1 a 6
        (3, 1238, 409, 1330, 480),  # como elas ficam na parede
        (4, 1182, 766, 1330, 830),  # nome e posição de cada TV
    ],
    corte=(310, 60, 2160, 1270),
    escala=0.62,
)

# ------------------------------------------------ 3. os horários (turnos)

annotate(
    "03-programacao-horarios.png",
    [
        (1, 960, 300, 1300, 300),    # NOVO HORÁRIO
        (2, 1266, 389, 1510, 389),   # quadro com nome, faixa de horas e dias do turno
        (3, 754, 776, 1180, 776),    # acrescentar tela ao que passa nessa TV
    ],
    corte=(310, 60, 2160, 1270),
    escala=0.62,
)

# --------------------------------------------- 4. publicar e o link da TV

# Padrão de painel lateral: recorte na coluna da esquerda e faixa clara à direita para
# as etiquetas. A coluna da direita, aqui, só repete a prévia pequena. O recorte começa
# abaixo do cabeçalho, senão a barra de etapas entra cortada no meio de uma palavra.
#
# Aqui não há seta para COPIAR e ABRIR: qualquer caminho até eles cruza o NOVO CÓDIGO ou
# a borda do cartão da TV 2. Os dois botões ficam logo abaixo do código, e a tabela os
# explica na mesma linha da seta 2.
annotate(
    "04-publicar-link-da-tv.png",
    [
        (1, 1206, 287, 1330, 287),    # PUBLICAR MUDANÇAS
        (2, 800, 650, 1330, 650),     # código e link desta TV
        (3, 1120, 1207, 1330, 1207),  # conectar pelo código que a TV mostra
    ],
    corte=(330, 150, 1260, 1250),
    margem_dir=170,
    escala=0.8,
)

# ------------------------------------------------------ 5. a TV no ar

# 2880x1620 (1920x1080 de TV vezes o device_scale_factor) cai em 1280x720 redondo.
passthrough("05-tv-no-ar.png", escala=1280 / 2880)

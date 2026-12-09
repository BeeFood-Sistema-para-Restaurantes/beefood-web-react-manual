"""Anota as imagens do manual de integração com o Toqan.

As puras saem do `capturar.py`, direto do portal da Toqan — print e nada mais. O
recorte, a faixa clara e as setas verdes numeradas são feitos aqui, e nada é
gravado na pura. Rodar duas vezes tem de dar os mesmos bytes.

Três decisões que valem para todas:

* **A coordenada é pixel da pura.** As telas cheias saem em 2160x1350 (viewport de
  1440x900 com densidade 1,5) e o `annotate()` traduz a coordenada depois do
  recorte — assim mexer no recorte não obriga a remedir nada.
* **A escala existe para igualar o tamanho aparente da letra.** As telas cheias
  entram reduzidas; a janela da autorização, que já nasce estreita, entra inteira.
* **A faixa clara (`margem`) é para etiqueta que não cabe dentro da tela.** A
  janela da autorização e o diálogo das ferramentas ocupam a largura toda do
  recorte: ali a etiqueta mora fora do print e a seta entra pela borda.

A conversa de exemplo tem seta só no que o leitor faz ou procura — tabela e total
são resultado, e a própria resposta já numera os cinco pedidos.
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


# ------------------------------------------------------------------- 1. a lista filtrada

# O filtro do topo é o que faz os dezesseis concorrentes saírem da tela: sem ele, o
# cartão da BeeFood é o último de uma lista longa. O recorte corta o rodapé vazio.
annotate(
    "01-conexoes-filtro-beefood.png",
    [
        (1, 310, 950, 620, 1020),   # Conexões externas, na coluna da esquerda
        (2, 1150, 196, 1500, 300),  # campo Buscar conexão, com BeeFood digitado
        (3, 1252, 748, 1460, 860),  # o + do cartão da BeeFood
    ],
    corte=(0, 0, 2160, 1060),
    escala=0.62,
)

# ------------------------------------------------------------------ 2. a autorização

# A janela abre estreita e com rolagem própria: a pura é `full_page`, para as treze
# permissões e o PERMITIR caberem na mesma imagem. As etiquetas vivem na faixa clara.
annotate(
    "02-conectar-com-beefood.png",
    [
        (1, 170, 376, -60, 376),    # AUTORIZANDO COMO + nome da loja
        (2, 530, 665, 790, 665),    # colunas LEITURA e ESCRITA
        (3, 655, 1721, 790, 1721),  # PERMITIR
    ],
    corte=(0, 0, 698, 1826),
    margem=110,
    margem_dir=110,
)

# -------------------------------------------------------- 3. o cartão já conectado

annotate(
    "03-conectado-e-menu.png",
    [
        (1, 1133, 550, 1620, 470),  # o selo Conectado
        (2, 1270, 652, 1620, 620),  # Gerenciar ferramentas
        (3, 1270, 713, 1620, 800),  # Desconectar
    ],
    corte=(0, 0, 2160, 830),
    escala=0.62,
)

# ------------------------------------------------------------- 4. as ferramentas

# O diálogo ocupa o recorte inteiro, e qualquer etiqueta por dentro cobriria a
# descrição da ferramenta: todas as três moram na faixa clara.
annotate(
    "04-gerenciar-ferramentas.png",
    [
        (1, 603, 240, 460, 240),     # Ativar todas
        (2, 603, 500, 460, 500),     # a chave de uma ferramenta
        (3, 1600, 1170, 1730, 1170),  # Salvar
    ],
    corte=(520, 100, 1660, 1250),
    margem=110,
    margem_dir=110,
)

# ----------------------------------------------------------- 5 e 6. a conversa

annotate(
    "05-conversa-pergunta-e-tabela.png",
    [
        (1, 400, 170, 620, 290),    # Nova conversa
        (2, 1840, 148, 2010, 148),  # a pergunta que foi feita
        (3, 1855, 650, 2010, 720),  # a tabela que a resposta montou
    ],
    corte=(0, 0, 2160, 1040),
    escala=0.62,
)

# O total dos trinta dias. É resultado, e leva seta só para o leitor achar o número.
annotate(
    "06-conversa-total-30-dias.png",
    [(1, 1420, 559, 1960, 500)],  # o total vendido nos últimos 30 dias
    corte=(560, 0, 2160, 1000),
    escala=0.8,
)

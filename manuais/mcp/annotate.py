"""Anota as imagens do manual de MCP.

Todas as puras vêm de `importar.py`: são os prints que a BeeFood publicou nas
páginas de `docs.beefood.app/docs/mcp`. Nenhuma delas pode ser refeita aqui — as
telas são do ChatGPT e do Claude, e a tela de consentimento só aparece com sessão
de lojista. Por isso cada print já chega com a marcação verde de quem montou a
página (retângulo em volta do alvo e, em alguns, uma seta sem número).

O que este script acrescenta é a **etiqueta numerada**, que é o que o texto do
manual cita. A seta nova corre por cima da que já existe, na mesma cor, para não
criar dois sistemas de marcação na mesma imagem.

Três decisões que valem para todas:

* **A coordenada é pixel da pura**, medida numa grade desenhada por cima dela. O
  recorte e a faixa clara são aplicados aqui dentro, e o `annotate()` traduz a
  coordenada — assim mexer no recorte depois não obriga a remedir nada.
* **O raio da etiqueta sai da largura final**, não da pura. As puras vão de 941 a
  1920 px, e é o tamanho depois do recorte que o leitor vê.
* **A `escala` existe por causa de um único print.** O do menu do ChatGPT saiu em
  1920 px de um layout de mil e poucos, ou seja, o dobro da densidade dos outros.
  Recortado sem reduzir, ele publica letra duas vezes maior que a das imagens
  vizinhas; reduzido a 0,55 fica do mesmo tamanho aparente.
* **A faixa clara (`margem`) existe para etiqueta que não cabe dentro da tela.**
  Diálogo centralizado tem campo encostado na borda esquerda; etiqueta ali cobriria
  o rótulo do campo. Com a faixa, ela mora fora do print e a seta entra pela borda.

Nada é gravado na pura. Rodar duas vezes tem de dar os mesmos bytes.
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


def annotate(nome, marcadores=(), saida=None, corte=None, margem=0, escala=1.0):
    """`marcadores` = (numero, alvo_x, alvo_y, etiqueta_x, etiqueta_y) em pixel da pura.

    `corte` = (x0, y0, x1, y1) na pura. `margem` = largura da faixa clara à esquerda,
    onde cabe a etiqueta cuja coordenada ficou antes de `x0`. `escala` reduz o recorte
    antes de desenhar.
    """
    pura = Image.open(os.path.join(SRC, nome)).convert("RGB")
    x0, y0, x1, y1 = corte or (0, 0, pura.size[0], pura.size[1])
    recorte = pura.crop((x0, y0, x1, y1))
    if escala != 1.0:
        recorte = recorte.resize(
            (round(recorte.size[0] * escala), round(recorte.size[1] * escala)),
            Image.LANCZOS,
        )
    base = Image.new("RGB", (recorte.size[0] + margem, recorte.size[1]), FAIXA)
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
    print("OK", saida or nome, f"{final.size[0]}x{final.size[1]}", f"({len(marcadores)} seta(s))")


# --------------------------------------------------------------- ChatGPT: conectar

# Onde a configuração mora. O print é de tela larga (1920) e quase tudo nele é
# área vazia; o recorte fica com a coluna da esquerda e o espaço onde a seta corre.
annotate(
    "01-chatgpt-menu-plugins.png",
    [(1, 165, 349, 300, 349)],  # item Plugins, na coluna da esquerda
    corte=(0, 115, 1230, 610),
    escala=0.55,
)

# O menu Adicionar aberto. A etiqueta fica abaixo, onde a seta publicada já aponta.
annotate(
    "02-chatgpt-adicionar-servidor-mcp.png",
    [(1, 895, 80, 895, 200)],  # Adicionar servidor MCP personalizado
    corte=(280, 0, 957, 250),
)

# O formulário. As quatro primeiras etiquetas vivem na faixa clara: dentro do
# diálogo qualquer círculo cobriria rótulo de campo.
annotate(
    "03-chatgpt-formulario.png",
    [
        (1, 296, 311, 195, 311),  # Nome
        (2, 296, 423, 195, 423),  # Conexão (URL do servidor)
        (3, 296, 475, 195, 475),  # Autenticação
        (4, 300, 650, 195, 650),  # Entendo e quero continuar
        (5, 672, 713, 800, 713),  # Criar como plugin
    ],
    corte=(230, 190, 880, 745),
    margem=60,
)

# O aviso do ChatGPT antes de sair para o BeeFood.
annotate(
    "04-chatgpt-continuar-em-beefood.png",
    [(1, 515, 700, 515, 840)],  # Continuar em BeeFood
    corte=(250, 230, 850, 900),
)

# ------------------------------------------- a tela de consentimento (a mesma nas duas)

# O print publicado mostra oito permissões, duas delas "(em breve)"; hoje a tela
# tem treze. A diferença está no texto do manual, não em seta nenhuma.
annotate(
    "05-conectar-com-beefood.png",
    [
        (1, 205, 30, 130, 80),    # endereço beefood.app na barra do navegador
        (2, 258, 305, 150, 305),  # AUTORIZANDO COMO + nome do restaurante
        (3, 690, 281, 800, 281),  # Trocar conta
        (4, 243, 438, 150, 438),  # quem está pedindo acesso
        (5, 712, 489, 820, 489),  # colunas Leitura e Escrita
        (6, 712, 937, 860, 937),  # PERMITIR
    ],
    corte=(100, 0, 935, 985),
)

# A primeira resposta com dado real, do lado do ChatGPT. Entra como contexto, sem
# etiqueta: o próprio ChatGPT numera os cinco pedidos, e etiqueta verde numerada por
# cima disso criaria dois sistemas de numeração na mesma imagem.
annotate(
    "06-chatgpt-resposta.png",
    corte=(250, 40, 1000, 845),
)

# ----------------------------------------------------------------- Claude: conectar

annotate(
    "07-claude-conectores.png",
    [
        (1, 150, 218, 205, 305),   # Personalização, na coluna da esquerda
        (2, 461, 170, 461, 305),   # aba Conectores
        (3, 980, 205, 1010, 330),  # Adicionar conector personalizado
    ],
    corte=(0, 30, 1045, 400),
)

annotate(
    "08-claude-nome-e-url.png",
    [
        (1, 300, 399, 220, 399),  # nome do conector
        (2, 302, 463, 220, 463),  # endereço do servidor
        (3, 745, 697, 875, 697),  # Continuar
    ],
    corte=(170, 265, 930, 730),
)

# A tela da armadilha: o Claude sugere "Sem login" e é a opção errada aqui.
annotate(
    "09-claude-autenticacao.png",
    [
        (1, 298, 267, 220, 267),  # Entrar agora
        (2, 298, 399, 220, 399),  # Sem login (Detectado) — não marcar
        (3, 298, 501, 220, 501),  # Usar a identidade publicada do Claude
        (4, 748, 926, 875, 926),  # Adicionar
    ],
    corte=(170, 45, 930, 960),
)

annotate(
    "10-claude-vincular.png",
    [(1, 667, 590, 667, 700)],  # Vincular
    corte=(420, 400, 900, 740),
)

# As permissões de ferramenta, que só existem no Claude — e o Desvincular.
annotate(
    "11-claude-permissoes-ferramentas.png",
    [
        (1, 840, 98, 840, 55),    # Desvincular
        (2, 745, 241, 660, 241),  # grupo das ferramentas somente leitura
        (3, 745, 487, 660, 487),  # grupo das ferramentas de gravação/exclusão
        (4, 305, 532, 240, 532),  # Authenticate and execute BeeFood request
    ],
    corte=(200, 25, 952, 640),
)

annotate(
    "12-claude-resposta.png",
    [
        (1, 520, 137, 440, 137),  # a pergunta
        (2, 300, 212, 215, 212),  # "Usou a integração BeeFood"
    ],
    corte=(255, 90, 946, 870),
    margem=60,
)

"""Anota as imagens do manual de acesso compartilhado.

Aqui convivem duas origens de imagem, e por isso o raio da etiqueta sai da largura:

* **capturas reais** (2160x1350), feitas por `capturar.py` na sandbox — a aba dentro
  de Configuração -> Usuários e o diálogo de convite preenchido;
* **imagens do material do dono** (`material-recebido/`), em 1280 px as telas e 760 px
  os e-mails. As telas são mockups fiéis e os e-mails são renderizações dos templates
  de verdade. Não dá para refotografar nenhuma delas sem convidar gente a sério, o que
  dispara e-mail real.

Toda tela do material traz, no rodapé, uma legenda que cita nome de componente interno
(`AcessosCompartilhados.tsx` e companhia). Essa legenda é cortada: o manual é para o
lojista, e nome de arquivo do sistema só confunde. O recorte é aplicado **depois** de
desenhar, então o alvo da seta continua valendo quando o corte muda.

As coordenadas estão em **pixel da pura**. Nas capturas reais elas saíram de
`python3 capturar.py medir`; nas imagens do material, de uma grade de coordenadas
desenhada por cima da pura.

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


def annotate(nome, marcadores=(), saida=None, corte=None):
    """`marcadores` = (numero, alvo_x, alvo_y, etiqueta_x, etiqueta_y) em pixel da pura."""
    img = Image.open(os.path.join(SRC, nome)).convert("RGBA")
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    # 29 px de raio na captura de 2160, 17 nas telas de 1280, 14 nos e-mails de 760.
    r = max(14, round(img.size[0] * 0.0135))
    w = max(3, round(img.size[0] * 0.0022))
    fnt = font(int(r * 1.25))
    for (num, ax, ay, bx, by) in marcadores:
        ang = math.atan2(ay - by, ax - bx)
        seta(d, bx + (r + 6) * math.cos(ang), by + (r + 6) * math.sin(ang), ax, ay, w)
        etiqueta(d, bx, by, r, num, fnt)
    final = Image.alpha_composite(img, camada).convert("RGB")
    if corte:
        final = final.crop(corte)
    final.save(os.path.join(OUT, saida or nome))
    print("OK", saida or nome, f"{final.size[0]}x{final.size[1]}", f"({len(marcadores)} seta(s))")


# ---------------------------------------------------------------- capturas reais

# Onde a tela mora: Configuração -> Usuários, quarta aba. O corte tira a metade de
# baixo, que é só o branco da lista vazia.
annotate(
    "01-aba-acessos-compartilhados.png",
    [
        (1, 165, 405, 420, 405),    # item Usuários, no menu de Configuração
        (2, 1360, 110, 1500, 110),  # aba Acessos compartilhados
        (3, 1990, 243, 1990, 380),  # botão Convidar pessoa, no topo da direita
    ],
    corte=(0, 0, 2160, 700),
)

# O convite preenchido. As etiquetas ficam fora do diálogo, na faixa escurecida: dentro
# dele qualquer círculo cobriria rótulo de campo.
annotate(
    "02-convidar-pessoa.png",
    [
        (1, 1435, 364, 1570, 364),    # campo E-mail
        (2, 1435, 760, 1570, 760),    # seletor Grupo de acesso
        (3, 1437, 975, 1570, 975),    # aviso de que o acesso vale para a empresa inteira
        (4, 1310, 1162, 1310, 1275),  # botão CONFIRMAR (F2)
    ],
    corte=(698, 115, 1700, 1325),
)

# ------------------------------------------------- telas do material (1280 px, 1x)

# A lista com as três situações possíveis. Os três selos são o assunto da imagem.
annotate(
    "tela-1-lista-acessos.png",
    [
        (1, 362, 265, 290, 265),    # selo Ativo
        (2, 362, 335, 290, 335),    # selo Aguardando criar a senha
        (3, 360, 405, 290, 405),    # selo Acesso revogado
        (4, 1152, 265, 1096, 265),  # os três pontinhos das Ações
    ],
    saida="03-lista-acessos.png",
    corte=(30, 10, 1250, 462),
)

# A tela que o link do convite abre, do lado de quem foi convidado.
annotate(
    "tela-4-criar-senha.png",
    [
        (1, 445, 244, 330, 244),  # "esta senha vale para todas as empresas"
        (2, 840, 476, 960, 476),  # botão CRIAR SENHA
    ],
    saida="04-criar-senha.png",
    corte=(30, 10, 1250, 648),
)

# O painel visto por quem entrou com acesso compartilhado.
annotate(
    "tela-5-seletor-de-ambiente.png",
    [
        (1, 843, 39, 1000, 39),  # faixa "Acesso compartilhado — você está operando..."
        (2, 350, 85, 520, 85),   # seletor de empresa, ao lado da logo
    ],
    saida="05-seletor-de-ambiente.png",
    corte=(30, 12, 1250, 362),
)

# A troca de empresa, para quem atende mais de uma.
annotate(
    "tela-6-trocar-ambiente.png",
    [
        (1, 895, 194, 1030, 194),  # marca da empresa em que a pessoa está agora
        (2, 560, 402, 640, 440),   # grupo de acesso de cada empresa
    ],
    saida="06-trocar-ambiente.png",
    corte=(30, 12, 1250, 536),
)

# Esqueci minha senha — o mesmo caminho para lojista e para convidado.
annotate(
    "tela-7-esqueci-minha-senha.png",
    [
        (1, 432, 196, 320, 196),  # campo E-mail
        (2, 848, 259, 960, 259),  # botão ENVIAR LINK (F2)
    ],
    saida="07-esqueci-minha-senha.png",
    corte=(30, 12, 1250, 346),
)

# ------------------------------------------- e-mails do material (760 px, 1x)
# Renderização dos templates de verdade. A seta marca sempre o botão, porque é o que
# muda de um e-mail para o outro: o primeiro manda criar senha, os outros só levam ao
# login. O prazo de cada link está no texto e na tabela do manual.

annotate(
    "email-1-criar-senha.png",
    [(1, 252, 260, 150, 260)],
    saida="08-email-convite-criar-senha.png",
)

annotate(
    "email-2-aviso-conta-ligada.png",
    [(1, 258, 341, 150, 341)],
    saida="09-email-quem-ja-usa-beefood.png",
)

annotate(
    "email-3-aviso-mais-uma-empresa.png",
    [(1, 258, 284, 150, 284)],
    saida="10-email-mais-uma-empresa.png",
)

annotate(
    "email-4-redefinir-senha.png",
    [(1, 258, 284, 150, 284)],
    saida="11-email-redefinir-senha.png",
)

# Sem botão nenhum: é só o aviso. Nada para apontar.
annotate(
    "email-5-acesso-encerrado.png",
    saida="12-email-acesso-encerrado.png",
)

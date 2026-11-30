"""Anota as capturas do manual da gaveta de dinheiro.

Aqui as coordenadas estão em **pixel da pura** (2160x1350), e não em fração, porque
quase toda imagem é recortada: misturar fração com recorte obriga a recalcular tudo a
cada ajuste de corte. Os números não foram estimados no olho — saíram de
`python3 capturar.py medir`, que lê a caixa de cada elemento no navegador e multiplica
por 1,5 (o `device_scale_factor` da captura). O recorte é aplicado **depois** de
desenhar, então o alvo continua valendo mesmo quando o corte muda.

A imagem 1 (`01-como-funciona.png`) não passa por aqui: é o desenho do `diagrama.py`.
A última é a tela do Windows, uma arte antiga que já vem com as próprias marcações do
fabricante — ela só é copiada, porque seta verde em cima de seta laranja embaralha.

Nada é gravado na pura. Rodar duas vezes tem de dar os mesmos bytes.
"""

import math
import os
import shutil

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
    r, w = 29, 5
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


# Passo 1 — onde as impressoras moram: Configuração -> Impressão, aba Impressoras.
# O recorte tira o cabeçalho da conta e o cartão do agente de impressão, que não tem
# nada a ver com a gaveta; o menu fica, porque é o caminho da tela.
annotate(
    "01-impressoras-cadastradas.png",
    [
        (1, 280, 468, 400, 545),   # item Impressão, no menu de Configuração
        (2, 1885, 632, 2080, 540),  # lápis da linha da impressora do caixa
    ],
    saida="02-impressoras-cadastradas.png",
    corte=(0, 425, 2160, 880),
)

# Passo 2 — o cartão Gaveta de Dinheiro, dentro do cadastro da impressora.
# A etiqueta do SALVAR vai para a faixa escurecida ao lado do modal: entre o botão e a
# borda sobram 37 px, e um círculo ali cobriria a palavra.
annotate(
    "02-card-gaveta-dinheiro.png",
    [
        (1, 1215, 996, 1150, 995),    # a chave "Esta impressora tem gaveta ... ligada"
        (2, 1240, 1159, 1165, 1159),  # botão TESTAR GAVETA
        (3, 1775, 1289, 1830, 1289),  # botão SALVAR (F2)
    ],
    saida="03-card-gaveta-dinheiro.png",
    corte=(350, 0, 1872, 1350),
)

# Passo 3 — a Impressora Caixa, no cartão "Impressora do meu usuário".
# Na foto as avançadas já estão abertas, então o link aparece como "Ocultar": fechadas,
# ele diz "Mostrar configurações avançadas". Está na tabela da imagem.
annotate(
    "03-impressora-caixa.png",
    [
        (1, 880, 879, 990, 879),   # link das configurações avançadas
        (2, 730, 746, 1250, 746),  # rótulo Impressora Caixa, com a POS-58C logo abaixo
    ],
    saida="04-impressora-caixa.png",
    corte=(430, 380, 2060, 925),
)

# Passo 4 — a tela Caixa: três das quatro situações e o botão de abrir à mão.
# As etiquetas descem para a primeira linha da tabela, nos vãos sem texto: entre os
# botões e o cabeçalho da tabela sobram 40 px, e lá o círculo cobriria o cabeçalho.
annotate(
    "04-caixa-abrir-gaveta.png",
    [
        (1, 260, 288, 340, 420),    # SANGRIA
        (2, 470, 288, 700, 420),    # ACRÉSCIMO
        (3, 720, 290, 1240, 420),   # ABRIR GAVETA
        (4, 1770, 272, 1900, 365),  # FECHAR CAIXA
    ],
    saida="06-caixa-abrir-gaveta.png",
    corte=(110, 90, 2050, 1252),
)

# Passo 5 — o histórico: toda tentativa fica registrada, deu certo ou não.
# As etiquetas ficam na área vazia abaixo da última linha, apontando para ela: assim
# nenhuma seta atravessa linha de tabela.
annotate(
    "05-historico-gaveta.png",
    [
        (1, 916, 740, 916, 830),    # etiqueta do tipo "Gaveta de Dinheiro"
        (2, 1767, 740, 1767, 830),  # coluna Depois, com o que aconteceu
        (3, 2088, 730, 2088, 830),  # escudo da liberação de segurança
    ],
    saida="07-historico-gaveta.png",
    corte=(330, 95, 2145, 900),
)

# A configuração antiga, no driver do Windows — a que precisa voltar para "No cash
# drawer present". Arte do fabricante, já marcada por ele; só copiamos.
shutil.copyfile(os.path.join(SRC, "01-control-id-gaveta.png"),
                os.path.join(OUT, "05-driver-antigo-windows.png"))
print("OK 05-driver-antigo-windows.png (cópia da arte do fabricante)")

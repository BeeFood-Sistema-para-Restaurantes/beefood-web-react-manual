"""Capturas do #139 — mais de um cardápio no cardápio digital.

São três imagens: a aba que liga os cardápios no painel e o cardápio do cliente nos dois
layouts (*Lista completa* e *Navegação por setores*). Cada imagem do cliente mostra o
celular e o computador juntos, então cada layout rende duas puras que o `annotate.py`
monta lado a lado.

    python3 capturar.py <comando>

    estado      imprime o que está ligado na aba e qual é o layout do cardápio
    painel      fotografa a aba Cardápios do Cardápio Digital
    cliente     fotografa o cardápio público no celular e no computador
    layout      troca o layout do cardápio (lista | setores)
    medir       imprime a caixa dos elementos em pixel da pura, para o annotate.py

Trava de segurança: só a sandbox 38311/39202.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "painel-entregador"))

from playwright.sync_api import sync_playwright  # noqa: E402
from beefood import abrir, after_click, api_get, limpar_tela, sessao  # noqa: E402

AQUI = Path(__file__).resolve().parent
PURAS = AQUI / "imagens-puras"
PURAS.mkdir(parents=True, exist_ok=True)

EMPRESA_PERMITIDA = 38311
FILIAL_PERMITIDA = 39202
SLUG = "beefood3"
CARDAPIO = f"https://menu.beefood.app/{SLUG}"
ADICIONAL = "Sushi"

# O cardápio público guarda a configuração por até um minuto: depois de mexer no painel,
# fotografar antes disso devolve a versão antiga.
ESPERA_CACHE = 75_000

UA_CELULAR = (
    "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36"
)
UA_COMPUTADOR = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
)


def conferir(s: dict):
    if s.get("empresaID") != EMPRESA_PERMITIDA or s.get("filialID") != FILIAL_PERMITIDA:
        raise SystemExit(f"sessão fora da sandbox: {s.get('empresaID')}/{s.get('filialID')}")


def rota_cardapios(s: dict) -> str:
    return (
        "/api/empresaDelivery2/cardapioDigital/cardapios/"
        f"{s['empresaID']}/{s['filialID']}/{s['usuarioID']}"
    )


def tirar(page, nome: str):
    limpar_tela(page)
    page.screenshot(path=str(PURAS / nome))
    print("pura:", nome)


def abrir_aba(page, aba: str):
    page.goto(f"https://beefood.app/cardapio-digital?tab={aba}", wait_until="domcontentloaded")
    after_click(page, 8000)
    limpar_tela(page)


def botao_layout(page, qual: str):
    """Os dois cartões de *Layout do cardápio*, em Configurações."""
    rotulo = "Navegação por setores" if qual == "setores" else "Lista completa"
    return page.locator("button").filter(has_text=rotulo).first


def layout_atual(page) -> str:
    """Lê qual cartão está marcado pela borda que o selecionado ganha."""
    for qual in ("setores", "lista"):
        classe = botao_layout(page, qual).get_attribute("class") or ""
        if "border-primary" in classe:
            return qual
    return "?"


def cmd_estado(page, s: dict):
    print("cardápios por canal:", api_get(page, rota_cardapios(s))[1])
    abrir_aba(page, "configuracoes")
    page.get_by_text("Layout do cardápio").first.scroll_into_view_if_needed()
    after_click(page, 2000)
    print("layout do cardápio:", layout_atual(page))


def cmd_painel(page, s: dict):
    """01: a aba Cardápios, com o cardápio adicional ligado nos dois canais."""
    abrir_aba(page, "cardapios")
    for canal in ("Delivery", "Presencial"):
        chave = page.locator(f'[aria-label="{canal} – {ADICIONAL}"]').first
        if chave.get_attribute("aria-checked") != "true":
            chave.click()
            after_click(page, 5000)
    after_click(page, 3000)
    tirar(page, "01-painel-aba-cardapios.png")


def cmd_layout(page, qual: str):
    """Troca o layout do cardápio público. Volta sozinho para `lista` no fim do manual."""
    abrir_aba(page, "configuracoes")
    page.get_by_text("Layout do cardápio").first.scroll_into_view_if_needed()
    after_click(page, 2000)
    print("antes:", layout_atual(page))
    if layout_atual(page) != qual:
        botao_layout(page, qual).click()
        after_click(page, 6000)
    print("depois:", layout_atual(page))


def cmd_cliente(p, nome: str):
    """Fotografa o cardápio público nas duas larguras. `nome` entra no arquivo."""
    for apelido, viewport, escala, ua, movel in (
        ("celular", (390, 844), 2, UA_CELULAR, True),
        ("computador", (1440, 900), 1.5, UA_COMPUTADOR, False),
    ):
        browser = p.chromium.launch(env={**os.environ, "LANG": "pt_BR.UTF-8", "LANGUAGE": "pt_BR"})
        ctx = browser.new_context(
            viewport={"width": viewport[0], "height": viewport[1]},
            device_scale_factor=escala,
            is_mobile=movel,
            has_touch=movel,
            locale="pt-BR",
            timezone_id="America/Sao_Paulo",
            user_agent=ua,
        )
        page = ctx.new_page()
        page.goto(CARDAPIO, wait_until="domcontentloaded")
        page.wait_for_timeout(16000)
        # O balão do WhatsApp e a faixa de cupom cobrem o que a imagem precisa mostrar. A
        # faixa some pelo próprio × dela; o balão é fixo e só sai por CSS.
        page.add_style_tag(content="""
            [class*="whatsapp" i], a[href*="wa.me"], button[aria-label*="WhatsApp" i] {
              display: none !important;
            }
        """)
        page.evaluate("""() => {
          const faixa = [...document.querySelectorAll('div,section')].find(
            el => /cupons! Aproveite/.test(el.textContent || '') && el.children.length <= 4);
          if (faixa) faixa.style.display = 'none';
        }""")
        page.wait_for_timeout(2500)
        arquivo = f"{nome}-{apelido}.png"
        page.screenshot(path=str(PURAS / arquivo))
        print("pura:", arquivo, page.viewport_size)
        browser.close()


def cmd_medir(page, s: dict, aba: str):
    """Caixa dos elementos em pixel da pura (DOM x 1.5), para o annotate.py."""
    abrir_aba(page, aba)
    alvos = {
        "menu lateral Cardápios": 'a[href*="tab=cardapios"]',
        "chave Delivery do adicional": f'[aria-label="Delivery – {ADICIONAL}"]',
        "chave Presencial do adicional": f'[aria-label="Presencial – {ADICIONAL}"]',
        "linha do principal": 'text=Principal',
        "aviso do pedido inteiro": 'text=recebe o pedido inteiro',
        "prévia Como o cliente vai ver": 'text=Como o cliente vai ver',
    }
    for nome, seletor in alvos.items():
        loc = page.locator(seletor).first
        if not loc.count():
            print(f"{nome:>32}: (não está na tela)")
            continue
        c = loc.bounding_box()
        print(f"{nome:>32}: x={c['x']*1.5:.0f}..{(c['x']+c['width'])*1.5:.0f} "
              f"y={c['y']*1.5:.0f}..{(c['y']+c['height'])*1.5:.0f}")


def main():
    comando = sys.argv[1] if len(sys.argv) > 1 else "estado"
    with sync_playwright() as p:
        if comando == "cliente":
            cmd_cliente(p, sys.argv[2] if len(sys.argv) > 2 else "cliente")
            return
        browser, ctx, page = abrir(p, "/cardapio-digital?tab=cardapios")
        s = sessao(page)
        conferir(s)
        print("SESSAO", {k: v for k, v in s.items() if k != "token"}, "\n")
        if comando == "estado":
            cmd_estado(page, s)
        elif comando == "painel":
            cmd_painel(page, s)
        elif comando == "layout":
            cmd_layout(page, sys.argv[2] if len(sys.argv) > 2 else "lista")
        elif comando == "medir":
            cmd_medir(page, s, sys.argv[2] if len(sys.argv) > 2 else "cardapios")
        else:
            raise SystemExit(f"comando desconhecido: {comando}")
        browser.close()


if __name__ == "__main__":
    main()

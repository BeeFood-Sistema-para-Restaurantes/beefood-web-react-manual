"""Capturas do #137 — conectar a BeeFood ao Toqan, a IA do iFood.

Cada etapa é um comando, porque conectar é passo único: se uma quebrar, repete-se só ela.

    TOQAN_USUARIO='...' TOQAN_SENHA='...' DISPLAY=:1 python3 capturar.py <etapa>

    lista        o /connections com o filtro BeeFood digitado
    conectar     abre o cartão da BeeFood, segue a autorização e fotografa o caminho
    conectado    só imprime a lista depois de conectar
    menu         o cartão conectado com o menu de três pontinhos aberto
    ferramentas  o diálogo Gerenciar ferramentas
    desconectar  desfaz a conexão (é o que permite refotografar a autorização)
    chat         cria a conversa de exemplo sobre vendas
    conversa     refotografa a conversa já criada, sem o balão do tour
    estado       só imprime o que está conectado hoje, sem tocar em nada

O login do portal é pelo **iFood Parceiros** e manda um código de 6 dígitos por e-mail:
quando o script avisar `PEDI O CODIGO`, grave os dígitos em `/tmp/toqan-codigo.txt`.
A autorização do lado do BeeFood usa a conta de testes (`contato@beefood.com.br`).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from playwright.sync_api import sync_playwright  # noqa: E402

from toqan import abrir, clicar, esperar, fechar_assistente, limpar_tela  # noqa: E402

SRC = Path(__file__).resolve().parent / "imagens-puras"
SRC.mkdir(exist_ok=True)

BF_USUARIO = "contato@beefood.com.br"
BF_SENHA = os.environ.get("BF_SENHA", "Beefoodx1*")  # conta de testes, descartável


def salvar(page, nome: str, alvo=None):
    limpar_tela(page)
    (alvo or page).screenshot(path=str(SRC / nome))
    print("PURA", nome, flush=True)


def fechar_avisos(page):
    """O assistente do WhatsApp, o balão da comunidade e os avisos cobrem a lista."""
    fechar_assistente(page)
    for seletor in ('button[aria-label*="echar" i]', 'button[aria-label*="lose" i]'):
        b = page.locator(seletor)
        for i in range(min(b.count(), 3)):
            try:
                if b.nth(i).is_visible():
                    b.nth(i).click()
                    esperar(page, 800)
            except Exception:
                pass
    esperar(page, 1200)


def campo_busca(page):
    return page.locator('input[placeholder*="uscar conex" i]').first


def cartao(page, nome: str):
    """O bloco do conector, pelo título.

    Tem de ser o **primeiro ancestral que contém botão**: o `div` imediato do título não
    tem o `+` (nem o ⋮ do cartão já conectado), e o clique estoura o tempo.
    """
    return page.locator(
        f'xpath=//*[normalize-space(text())="{nome}"]/ancestor::div[.//button][1]'
    ).first


def abrir_menu(page):
    fechar_avisos(page)
    campo_busca(page).fill("BeeFood")
    esperar(page, 4000)
    cartao(page, "BeeFood").locator("button").last.click()
    esperar(page, 3000)


def texto_da_tela(page, quantos=1500):
    print("-" * 50, page.url, flush=True)
    print(page.inner_text("body")[:quantos], flush=True)


# --------------------------------------------------------------------------- etapas
def etapa_lista(page):
    fechar_avisos(page)
    campo_busca(page).click()
    campo_busca(page).type("BeeFood", delay=120)
    esperar(page, 4000)
    salvar(page, "01-conexoes-filtro-beefood.png")
    texto_da_tela(page, 700)


def etapa_conectar(page):
    fechar_avisos(page)
    if os.environ.get("BF_DESLOGAR"):
        # Sem isto a janela da autorização pula o login: a sessão do painel já está
        # neste navegador. Limpa-se só o domínio do BeeFood, nunca o do portal.
        page.context.clear_cookies(domain="beefood.app")
        page.context.clear_cookies(domain=".beefood.app")
    campo_busca(page).fill("BeeFood")
    esperar(page, 4000)

    antes = set(page.context.pages)
    cartao(page, "BeeFood").locator("button").last.click()
    esperar(page, 8000)

    novas = [a for a in page.context.pages if a not in antes]
    if novas:
        aba = novas[0]
        aba.wait_for_load_state("domcontentloaded")
        esperar(aba, 8000)
        print("ABA NOVA:", aba.url, flush=True)
    else:
        aba = page
        print("MESMA ABA:", page.url, flush=True)
        page.screenshot(path="/tmp/toqan/dialogo-conectar.png")
    print(aba.inner_text("body")[:1500], flush=True)

    # Login do BeeFood, quando a sessão do painel não existe neste navegador. Não entra
    # no manual: é a tela de entrar no painel, igual à de todo dia.
    if aba.locator("input#emailOrWhatsapp").count():
        aba.fill("input#emailOrWhatsapp", BF_USUARIO)
        aba.fill("input#password", BF_SENHA)
        aba.get_by_role("button", name="ENTRAR").first.click()
        esperar(aba, 15000)

    print("AUTORIZACAO:", aba.url, flush=True)
    print(aba.inner_text("body")[:2000], flush=True)
    limpar_tela(aba)
    # A autorização abre numa **janela estreita** com rolagem própria: só `full_page`
    # pega as treze permissões e o PERMITIR na mesma imagem.
    aba.screenshot(path=str(SRC / "02-conectar-com-beefood.png"), full_page=True)
    print("PURA 02-conectar-com-beefood.png", flush=True)

    permitir = aba.get_by_role("button", name="PERMITIR")
    if permitir.count():
        permitir.first.click()
        # A janela da autorização **se fecha sozinha** depois do PERMITIR: esperar nela
        # estoura com `TargetClosedError`. Quem espera é a aba do portal.
        esperar(page, 12000)
        print("DEPOIS DO PERMITIR: aba fechada?", aba.is_closed(), flush=True)
    esperar(page, 12000)
    fechar_avisos(page)
    texto_da_tela(page, 800)


def etapa_conectado(page):
    fechar_avisos(page)
    campo_busca(page).fill("BeeFood")
    esperar(page, 4000)
    texto_da_tela(page, 800)


def etapa_menu(page):
    """O ⋮ do cartão já conectado: é por onde se desconecta."""
    fechar_avisos(page)
    campo_busca(page).fill("BeeFood")
    esperar(page, 4000)
    cartao(page, "BeeFood").locator("button").last.click()
    esperar(page, 3000)
    salvar(page, "03-conectado-e-menu.png")
    texto_da_tela(page, 1200)
    print("itens de menu:", page.locator('[role=menuitem], [role=menu] button, [role=dialog] button')
          .all_inner_texts()[:12], flush=True)


def etapa_ferramentas(page):
    """⋮ → Gerenciar ferramentas: o que a BeeFood entregou ao Toqan."""
    abrir_menu(page)
    page.get_by_text("Gerenciar ferramentas", exact=True).first.click()
    esperar(page, 8000)
    salvar(page, "04-gerenciar-ferramentas.png")
    print("ferramentas:", [l for l in page.inner_text("body").splitlines()
                           if l.startswith("Beefood_")], flush=True)


def etapa_desconectar(page):
    """Desconectar, para refotografar a autorização — e para documentar o caminho."""
    abrir_menu(page)
    page.get_by_text("Desconectar", exact=True).first.click()
    esperar(page, 5000)
    texto_da_tela(page, 900)
    print("botoes:", page.locator('[role=dialog] button').all_inner_texts()[:8], flush=True)
    # A confirmação não entra no manual (não mostra nada novo), mas o clique é o que
    # devolve o cartão para *Disponível* e deixa a autorização refotografável.
    clicar(page, "Desconectar", "Confirmar", "Sim")
    esperar(page, 8000)
    texto_da_tela(page, 500)


def etapa_chat(page):
    page.goto("https://portal.restaurantes.toqan.com.br/", wait_until="domcontentloaded")
    esperar(page, 8000)
    fechar_avisos(page)
    limpar_tela(page)
    page.screenshot(path="/tmp/toqan/chat-01-nova-conversa.png")
    texto_da_tela(page, 700)

    pergunta = os.environ.get(
        "PERGUNTA",
        "No BeeFood, liste os últimos 5 pedidos do meu restaurante com valor e forma de "
        "pagamento, e diga quanto vendi nos últimos 30 dias.",
    )
    caixa = page.locator("textarea, [contenteditable=true]").first
    caixa.click()
    caixa.type(pergunta, delay=25)
    esperar(page, 2000)
    page.screenshot(path="/tmp/toqan/chat-02-pergunta.png")

    page.keyboard.press("Enter")
    for _ in range(24):
        esperar(page, 10000)
        texto = page.inner_text("body")
        if "BeeFood" in texto and ("pedido" in texto.lower() or "R$" in texto):
            break
    esperar(page, 6000)
    fechar_avisos(page)
    page.screenshot(path="/tmp/toqan/chat-03-resposta.png")
    texto_da_tela(page, 3000)


def etapa_conversa(page):
    """Refotografa a conversa já existente, sem o balão do tour por cima."""
    page.goto("https://portal.restaurantes.toqan.com.br/chats", wait_until="domcontentloaded")
    esperar(page, 8000)
    fechar_avisos(page)
    texto_da_tela(page, 600)
    # O `a[href*=/chat]` da lista fica atrás da barra lateral e do toolbar; o que
    # funciona é clicar no **título visível** da conversa.
    titulo = os.environ.get("CONVERSA", "Pedidos recentes e vendas")
    page.get_by_text(titulo, exact=False).first.click()
    esperar(page, 12000)
    print("abri:", page.url, flush=True)
    fechar_avisos(page)

    # O balão "Conheça o Toqan" cobre o canto de cima e tem botão de texto, não de ícone.
    for nome in ("Fechar", "Fechar modal"):
        b = page.get_by_role("button", name=nome)
        if b.count() and b.first.is_visible():
            b.first.click()
            esperar(page, 1500)

    # A conversa abre **no fim**; o total de 30 dias já está na tela.
    salvar(page, "06-conversa-total-30-dias.png")

    # Para a pergunta e a tabela, subir dentro da área da conversa (a roda do mouse, não
    # a tecla Home: a rolagem é do container, não da janela).
    page.mouse.move(900, 400)
    page.mouse.wheel(0, -1400)
    esperar(page, 4000)
    salvar(page, "05-conversa-pergunta-e-tabela.png")
    texto_da_tela(page, 2000)


def etapa_estado(page):
    fechar_avisos(page)
    texto_da_tela(page, 3000)


ETAPAS = {
    "lista": etapa_lista,
    "conectar": etapa_conectar,
    "conectado": etapa_conectado,
    "menu": etapa_menu,
    "ferramentas": etapa_ferramentas,
    "desconectar": etapa_desconectar,
    "chat": etapa_chat,
    "conversa": etapa_conversa,
    "estado": etapa_estado,
}

if __name__ == "__main__":
    nome = sys.argv[1] if len(sys.argv) > 1 else "estado"
    if nome not in ETAPAS:
        raise SystemExit(f"etapas: {', '.join(ETAPAS)}")
    with sync_playwright() as p:
        browser, ctx, page = abrir(p, "/connections")
        try:
            ETAPAS[nome](page)
        finally:
            ctx.storage_state(path="/tmp/toqan-storage.json")
            ctx.close()
            browser.close()

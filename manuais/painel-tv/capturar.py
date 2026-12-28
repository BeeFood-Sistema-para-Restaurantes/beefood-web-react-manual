"""Capturas do #138 — Painel de TV.

O manual é curto: mostra onde o aplicativo fica, como o painel é montado, como os
horários mudam o que passa em cada TV, onde está o link de cada tela e o resultado
na TV. Cada etapa é um comando, porque montar o painel é demorado e nenhuma captura
precisa repetir o que já deu certo.

    python3 capturar.py <comando>

    estado      lista os painéis que já existem na sandbox, sem tocar em nada
    montar      cria o painel de exemplo (modelo Duas TVs) e publica
    capturar    fotografa as telas (cartão, TVs, programação, publicar)
    tv          abre o link de uma TV publicada e fotografa o que passa nela
    medir       imprime a caixa dos elementos em pixel da pura, para o annotate.py
    limpar      exclui o painel de exemplo

Trava de segurança: só a sandbox 38311/39202.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "painel-entregador"))

from playwright.sync_api import sync_playwright  # noqa: E402
from beefood import abrir, after_click, limpar_tela, sessao  # noqa: E402

AQUI = Path(__file__).resolve().parent
PURAS = AQUI / "imagens-puras"
PURAS.mkdir(parents=True, exist_ok=True)

EMPRESA_PERMITIDA = 38311
FILIAL_PERMITIDA = 39202
PAINEL = "https://beefood.app"
NOME_PAINEL = "Balcão do Manual"


def botao_publicar(page):
    """O botão que publica, e nunca a etapa 5 da barra de etapas.

    `get_by_role("button", name="PUBLICAR")` casa sem olhar maiúscula e pega primeiro a
    aba *5 Publicar* do topo — clicar nela não publica nada e não dá erro nenhum.
    O botão de verdade é o único com o texto em caixa alta no DOM.
    """
    return page.locator("button").filter(has_text=re.compile(r"PUBLICAR")).first


def conferir_alvo(s: dict):
    if int(s["empresaID"]) != EMPRESA_PERMITIDA or int(s["filialID"]) != FILIAL_PERMITIDA:
        raise SystemExit(
            f"ABORTADO: alvo {s['empresaID']}/{s['filialID']} fora da sandbox "
            f"{EMPRESA_PERMITIDA}/{FILIAL_PERMITIDA}"
        )


def preparar(page, rota: str, espera: int = 9000):
    page.goto(f"{PAINEL}{rota}", wait_until="domcontentloaded")
    after_click(page, espera)
    limpar_tela(page)
    page.wait_for_timeout(1200)


def descansar(page):
    """Sem foco e com o ponteiro longe: botão com hover pintado estraga a captura."""
    page.evaluate("() => document.activeElement && document.activeElement.blur()")
    page.mouse.move(40, 840)
    page.wait_for_timeout(800)


def tirar(page, nome, alvo=None):
    limpar_tela(page)
    (alvo or page).screenshot(path=str(PURAS / nome))
    print("pura:", nome)


def medir(page, rotulo: str, alvo):
    """Caixa do elemento em pixel da pura (a captura sai com device_scale_factor=1.5)."""
    if not alvo.count():
        print(f"  {rotulo:<38} (não está na tela)")
        return
    c = alvo.first.bounding_box()
    if not c:
        print(f"  {rotulo:<38} (sem caixa)")
        return
    e = {k: round(v * 1.5) for k, v in c.items()}
    print(f"  {rotulo:<38} x {e['x']}..{e['x'] + e['width']}  "
          f"y {e['y']}..{e['y'] + e['height']}  centro ({e['x'] + e['width'] // 2}, "
          f"{e['y'] + e['height'] // 2})")


def cmd_estado(page, s: dict):
    preparar(page, "/painel-tv")
    print("url:", page.url)
    cartoes = page.locator('button[aria-label^="Abrir "]')
    print("painéis na lista:", cartoes.count())
    for i in range(cartoes.count()):
        print("  -", cartoes.nth(i).get_attribute("aria-label"))
        bloco = cartoes.nth(i).locator("xpath=ancestor::div[1]")
        print("   ", " | ".join(bloco.inner_text().split("\n")))
    print("\ntexto do topo:\n", page.locator("h1").first.inner_text())


def abrir_painel(page, etapa: int = 1):
    """Abre o painel de exemplo direto na etapa pedida. Devolve o id da URL."""
    preparar(page, "/painel-tv")
    cartao = page.locator(f'button[aria-label="Abrir {NOME_PAINEL}"]')
    if not cartao.count():
        raise SystemExit(f'o painel "{NOME_PAINEL}" não existe: rode `montar` antes')
    cartao.first.click()
    after_click(page, 7000)
    painel_id = page.url.rstrip("/").split("/")[-1].split("?")[0]
    page.goto(f"{PAINEL}/painel-tv/{painel_id}?etapa={etapa}", wait_until="domcontentloaded")
    after_click(page, 9000)
    limpar_tela(page)
    page.wait_for_timeout(1500)
    return painel_id


def cmd_montar(page, s: dict):
    """Cria o painel de exemplo pelo modelo *Duas TVs lado a lado* e publica.

    O modelo já deixa as duas telas prontas; a etapa Conteúdo distribui os setores
    sozinha na primeira visita, e sem isso o PUBLICAR fica bloqueado.
    """
    preparar(page, "/painel-tv")
    if page.locator(f'button[aria-label="Abrir {NOME_PAINEL}"]').count():
        print("o painel de exemplo já existe")
        return
    criar = page.get_by_role("button", name="CRIAR PRIMEIRO PAINEL")
    if not criar.count():
        criar = page.get_by_role("button", name="NOVO PAINEL")
    criar.first.click()
    after_click(page, 3000)
    page.get_by_role("button", name="Duas TVs lado a lado").first.click()
    page.wait_for_timeout(600)
    page.get_by_role("button", name="CRIAR PAINEL").first.click()
    after_click(page, 12000)
    painel_id = page.url.rstrip("/").split("/")[-1].split("?")[0]
    print("painel criado:", painel_id)

    nome = page.get_by_label("Nome do painel")
    nome.fill(NOME_PAINEL)
    page.wait_for_timeout(2500)

    for etapa in (2, 3, 4, 5):
        page.goto(f"{PAINEL}/painel-tv/{painel_id}?etapa={etapa}", wait_until="domcontentloaded")
        after_click(page, 9000)
        print(f"  etapa {etapa} aberta")
    limpar_tela(page)
    faltas = page.locator("ul.text-destructive li").all_inner_texts()
    print("pendências antes de publicar:", faltas)
    publicar = botao_publicar(page)
    print("botão de publicar habilitado:", publicar.is_enabled())
    publicar.click()
    after_click(page, 9000)
    print("avisos:", page.locator("[data-sonner-toast]").all_inner_texts())
    for linha in page.locator("p.font-mono").all_inner_texts():
        print("  código de TV:", linha)


def cap_aplicativos(page):
    """01: onde o aplicativo fica, achado pela busca de Aplicativos."""
    preparar(page, "/aplicativos")
    busca = page.get_by_placeholder("Buscar aplicativo...")
    busca.first.fill("Painel de TV")
    after_click(page, 3000)
    descansar(page)
    tirar(page, "01-aplicativos-painel-tv.png")


def cap_tvs(page):
    """02: a etapa TVs — quantidade, arranjo, posição e o desenho da parede."""
    abrir_painel(page, etapa=1)
    descansar(page)
    tirar(page, "02-etapa-tvs.png")


def cap_programacao(page):
    """03: a etapa Programação, com um segundo horário criado para a foto.

    O painel de exemplo nasce só com o *Dia todo*; sem um horário extra a foto não
    mostraria o que o manual explica (dias, faixa de hora e telas diferentes por turno).
    """
    abrir_painel(page, etapa=4)
    if len(page.locator("button:has(svg.lucide-clock)").all()) < 2:
        page.get_by_role("button", name="NOVO HORÁRIO").first.click()
        after_click(page, 4000)
    # O quadro com nome, faixa de hora e dias da semana só aparece com um turno que não
    # seja o *Dia todo* selecionado. Criar o horário já o seleciona; em painel que já tem
    # o turno, é preciso clicar nele, senão a foto sai sem os campos que o manual explica.
    page.get_by_role("button", name="Almoço").first.click()
    after_click(page, 4000)
    descansar(page)
    tirar(page, "03-programacao-horarios.png")


def cap_publicar(page):
    """04: a etapa Publicar — o botão, o código e o link de cada TV."""
    abrir_painel(page, etapa=5)
    descansar(page)
    tirar(page, "04-publicar-link-da-tv.png")


def cap_tv(ctx, codigo: str):
    """05: o que passa na TV, no tamanho de uma TV (1920x1080).

    A página da TV é outro pacote, feito para o navegador da TV: abre sem login, só com
    o código. Então a captura é em outra aba, sem a sessão do painel.
    """
    tv = ctx.new_page()
    tv.set_viewport_size({"width": 1920, "height": 1080})
    tv.goto(f"{PAINEL}/tv/{codigo}", wait_until="domcontentloaded")
    tv.wait_for_timeout(20000)
    tv.screenshot(path=str(PURAS / "05-tv-no-ar.png"))
    print("pura: 05-tv-no-ar.png (código", codigo + ")")
    tv.close()


def cmd_medir(page, s: dict):
    print("/aplicativos")
    preparar(page, "/aplicativos")
    busca = page.get_by_placeholder("Buscar aplicativo...")
    busca.first.fill("Painel de TV")
    after_click(page, 3000)
    medir(page, "campo de busca", busca)
    medir(page, "cartão Painel de TV", page.get_by_text("Seu cardápio nas TVs da loja")
          .first.locator("xpath=ancestor::div[3]"))
    medir(page, "menu Aplicativos", page.get_by_role("button", name="Aplicativos", exact=True))

    print("\netapa 1 — TVs")
    abrir_painel(page, etapa=1)
    medir(page, "barra de etapas", page.locator('nav[aria-label="Etapas"]'))
    medir(page, "mais uma TV", page.get_by_role("button", name="Mais uma TV"))
    medir(page, "contador de TVs", page.locator('b[aria-live="polite"]'))
    medir(page, "opção Lado a lado", page.get_by_text("Lado a lado").first)
    medir(page, "opção Livre", page.get_by_text("Livre").first)
    medir(page, "Em pé", page.get_by_text("Em pé").first)
    medir(page, "nome da TV 1", page.get_by_label("Nome da TV 1"))
    medir(page, "juntar as TVs", page.get_by_text("Juntar as TVs em uma imagem só").first)
    medir(page, "prévia da parede", page.get_by_text("Sua parede de TVs").first)
    medir(page, "VER PASSANDO", page.get_by_role("button", name="VER PASSANDO"))
    medir(page, "CONTINUAR", page.get_by_role("button", name="CONTINUAR"))

    print("\netapa 4 — Programação")
    abrir_painel(page, etapa=4)
    medir(page, "NOVO HORÁRIO", page.get_by_role("button", name="NOVO HORÁRIO"))
    medir(page, "horário Dia todo", page.get_by_role("button", name="Dia todo"))
    medir(page, "horário Almoço", page.get_by_role("button", name="Almoço"))
    medir(page, "campo Das", page.get_by_text("Das", exact=True))
    medir(page, "dias da semana", page.get_by_label("Segunda"))
    medir(page, "cartão da tela da TV 1", page.get_by_label("Editar Balcão").first)
    medir(page, "tempo em segundos", page.get_by_label("Mais tempo em Balcão").first)
    medir(page, "mais uma tela", page.get_by_text("Tela", exact=True).first)

    print("\netapa 5 — Publicar")
    abrir_painel(page, etapa=5)
    medir(page, "botão de publicar", botao_publicar(page))
    medir(page, "código da TV 1", page.locator("p.font-mono").first)
    medir(page, "link da TV 1", page.get_by_text("beefood.app/tv/", exact=False).nth(1))
    medir(page, "QR Code da TV 1", page.locator("svg[height='76']").first)
    medir(page, "COPIAR", page.get_by_role("button", name="COPIAR").first)
    medir(page, "ABRIR", page.get_by_role("button", name="ABRIR").first)
    medir(page, "situação No ar", page.get_by_text("No ar", exact=True).first)
    medir(page, "conectar pelo QR da TV", page.get_by_text("A TV mostra um QR Code?").first)


def cmd_final(page, ctx):
    """Publica o que estiver pendente, deixa a TV aberta e refotografa a etapa Publicar.

    A ordem importa: a situação *No ar* só aparece enquanto a TV manda sinal (menos de
    dois minutos), então a aba da TV fica aberta enquanto a foto da etapa é tirada.
    """
    abrir_painel(page, etapa=5)
    botao = botao_publicar(page)
    if botao.is_enabled():
        botao.click()
        after_click(page, 8000)
        print("publicado de novo")
    codigos = [c.strip() for c in page.locator("p.font-mono").all_inner_texts()]
    print("códigos das TVs:", codigos)

    tv = ctx.new_page()
    tv.set_viewport_size({"width": 1920, "height": 1080})
    tv.goto(f"{PAINEL}/tv/{codigos[0]}", wait_until="domcontentloaded")
    tv.wait_for_timeout(25000)
    tv.screenshot(path=str(PURAS / "05-tv-no-ar.png"))
    print("pura: 05-tv-no-ar.png (código", codigos[0] + ")")

    abrir_painel(page, etapa=5)
    print("situação das TVs:", page.locator('[class*="StatusBadge"], span').filter(
        has_text=re.compile(r"No ar|Nunca conectou|Sem sinal")).all_inner_texts()[:4])
    descansar(page)
    tirar(page, "04-publicar-link-da-tv.png")
    tv.close()


def cmd_destaques(page, s: dict):
    """Escolhe à mão os dois produtos grandes da tela Balcão da TV 1.

    Sem isso o painel escolhe sozinho, e o cardápio da sandbox tem produto clonado: a TV
    saía com *Combo Crispy Bbq* e *Combo Crispy Bbq - Clone* lado a lado, que é sujeira de
    ambiente de teste e não serve para ilustrar manual.
    """
    abrir_painel(page, etapa=4)
    page.get_by_label("Editar Balcão").first.click()
    after_click(page, 4000)
    dlg = page.locator('[role="dialog"]').last
    for i, produto in enumerate(("Combo One Burger", "One Classic")):
        dlg.locator('button:has(svg.lucide-chevron-down)').nth(i).click()
        page.wait_for_timeout(1200)
        page.get_by_label("Buscar produto").fill(produto)
        page.wait_for_timeout(1500)
        escolha = page.locator('[data-radix-popper-content-wrapper] button').filter(
            has_text=produto).first
        print("escolhendo:", escolha.inner_text().replace("\n", " "))
        escolha.click()
        page.wait_for_timeout(1500)
    dlg.get_by_role("button", name="PRONTO").first.click()
    after_click(page, 4000)
    print("telas da TV 1 agora:", page.locator("p.text-xs").first.inner_text())


def cmd_esconder_clones(page, s: dict):
    """Tira das TVs os produtos com *Clone* no nome.

    São sujeira de ambiente de teste (ficaram de manuais antigos de importação de
    cardápio) e apareciam na grade da TV ao lado do original, com o mesmo preço.
    """
    abrir_painel(page, etapa=2)
    # O rótulo do setor é "4 produtos" enquanto tudo está na tela e "3 de 4" depois que
    # algum produto é escondido — o seletor precisa casar com os dois, senão a lista
    # encolhe no meio do laço e o índice seguinte não existe mais.
    SETOR = re.compile(r"(\d+ produtos?|\d+ de \d+)$")
    nomes = [c.split("\n")[0] for c in page.locator("button").filter(has_text=SETOR).all_inner_texts()]
    print("setores nas TVs:", nomes)
    for i, setor in enumerate(nomes):
        cartao = page.locator("button").filter(has_text=SETOR).nth(i)
        cartao.click()
        after_click(page, 4000)
        busca = page.get_by_label("Buscar produto do setor")
        if not busca.count():
            print("o setor", setor, "não abriu a lista de produtos")
            continue
        busca.fill("Clone")
        page.wait_for_timeout(2500)
        caixas = page.locator('button[role="checkbox"][data-state="checked"]')
        print(f"{setor}: {caixas.count()} clone(s) marcados")
        for _ in range(caixas.count()):
            caixas.first.click()
            page.wait_for_timeout(900)
        page.wait_for_timeout(2500)
    abrir_painel(page, etapa=5)
    botao = botao_publicar(page)
    if botao.is_enabled():
        botao.click()
        after_click(page, 8000)
        print("publicado")


def cmd_paginas(page, ctx):
    """Fotografa várias páginas do ciclo da TV 1, para escolher a melhor.

    A tela *Balcão* do exemplo tem cinco páginas de 15 s: o que aparece depende do
    instante do print, e nem toda página é boa de publicar (o cardápio da sandbox tem
    produto clonado, com nome repetido). As candidatas vão para `/tmp`, e só a escolhida
    entra em `imagens-puras/`.
    """
    abrir_painel(page, etapa=5)
    codigo = page.locator("p.font-mono").first.inner_text().strip()
    tv = ctx.new_page()
    tv.set_viewport_size({"width": 1920, "height": 1080})
    tv.goto(f"{PAINEL}/tv/{codigo}", wait_until="domcontentloaded")
    tv.wait_for_timeout(15000)
    for i in range(5):
        tv.screenshot(path=f"/tmp/tv-pagina-{i + 1}.png")
        print("candidata: /tmp/tv-pagina-%d.png" % (i + 1))
        tv.wait_for_timeout(15500)
    tv.close()


def cmd_capturar(page, ctx, passos: set[str]):
    if "aplicativos" in passos:
        cap_aplicativos(page)
    if "tvs" in passos:
        cap_tvs(page)
    if "programacao" in passos:
        cap_programacao(page)
    if "publicar" in passos:
        cap_publicar(page)
    if "tv" in passos:
        abrir_painel(page, etapa=5)
        codigos = page.locator("p.font-mono").all_inner_texts()
        print("códigos das TVs:", codigos)
        cap_tv(ctx, codigos[0].strip())


def cmd_publicar(page, s: dict):
    """Publica o painel de exemplo e confere o que mudou na tela."""
    abrir_painel(page, etapa=5)
    titulo = page.locator("h3").first
    print("antes:", titulo.inner_text())
    page.on("console", lambda m: print("  console:", m.type, m.text[:200]))
    page.on("response", lambda r: print("  resposta:", r.status, r.url[-60:])
            if "painel-tv" in r.url else None)
    botao = botao_publicar(page)
    print("habilitado:", botao.is_enabled(), "| texto:", botao.inner_text())
    botao.click()
    page.wait_for_timeout(2500)
    print("avisos:", page.locator("[data-sonner-toast]").all_inner_texts())
    after_click(page, 6000)
    print("depois:", titulo.inner_text())


def cmd_limpar(page, s: dict):
    preparar(page, "/painel-tv")
    botao = page.locator(f'button[aria-label="Excluir {NOME_PAINEL}"]')
    if not botao.count():
        print("não há painel de exemplo para excluir")
        return
    botao.first.click()
    page.wait_for_timeout(1500)
    page.get_by_role("button", name="EXCLUIR").first.click()
    after_click(page, 5000)
    print("painéis depois da limpeza:", page.locator('button[aria-label^="Abrir "]').count())


if __name__ == "__main__":
    comando = sys.argv[1] if len(sys.argv) > 1 else "estado"
    with sync_playwright() as p:
        browser, ctx, page = abrir(p, "/painel-tv")
        s = sessao(page)
        conferir_alvo(s)
        print("SESSAO", {k: v for k, v in s.items() if k != "token"}, "\n")
        if comando == "estado":
            cmd_estado(page, s)
        elif comando == "montar":
            cmd_montar(page, s)
        elif comando == "capturar":
            cmd_capturar(page, ctx, set(sys.argv[2:]) or
                         {"aplicativos", "tvs", "programacao", "publicar", "tv"})
        elif comando == "clones":
            cmd_esconder_clones(page, s)
        elif comando == "destaques":
            cmd_destaques(page, s)
        elif comando == "paginas":
            cmd_paginas(page, ctx)
        elif comando == "medir":
            cmd_medir(page, s)
        elif comando == "final":
            cmd_final(page, ctx)
        elif comando == "publicar":
            cmd_publicar(page, s)
        elif comando == "limpar":
            cmd_limpar(page, s)
        else:
            print("comando desconhecido:", comando)
        browser.close()

"""Captura as telas da gaveta de dinheiro (#135, reescrita do #55).

O que o manual precisa fotografar é **só configuração**: o card *Gaveta de Dinheiro* no
cadastro da impressora, a escolha da **Impressora Caixa** do usuário, o botão
**ABRIR GAVETA** no caixa e a linha que a abertura deixa no histórico.

O que ele **não** pode fotografar é a gaveta abrindo: a ordem é de mão única (a impressora
recebe o pulso e ninguém lê o retorno) e nesta máquina não há impressora nem servidor de
impressão local. Então nada aqui simula sucesso — a parte física é explicada pelo desenho
do `diagrama.py`, e a mensagem de cada desfecho entra como tabela no manual.

Comandos:

    python3 capturar.py estado      # impressoras, gavetaAtiva, Impressora Caixa e log
    python3 capturar.py capturar    # liga a gaveta na POS-58C e fotografa as cinco telas
    python3 capturar.py capturar lista card minha caixa historico   # só parte
    python3 capturar.py limpar      # desliga a gaveta e devolve a Impressora Caixa

Trava de segurança: só a sandbox 38311/39202.
"""
from __future__ import annotations

import json
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "painel-entregador"))

from playwright.sync_api import sync_playwright
from beefood import abrir, after_click, api_get, limpar_tela, sessao

AQUI = Path(__file__).resolve().parent
PURAS = AQUI / "imagens-puras"
PURAS.mkdir(parents=True, exist_ok=True)

EMPRESA_PERMITIDA = 38311
FILIAL_PERMITIDA = 39202

PAINEL = "https://beefood.app"

# A impressora do caixa do sandbox: 58 mm, modelo CustomPos, que tem comando de gaveta.
IMPRESSORA = "POS-58C"


def conferir_alvo(s: dict):
    if int(s["empresaID"]) != EMPRESA_PERMITIDA or int(s["filialID"]) != FILIAL_PERMITIDA:
        raise SystemExit(
            f"ABORTADO: alvo {s['empresaID']}/{s['filialID']} fora da sandbox "
            f"{EMPRESA_PERMITIDA}/{FILIAL_PERMITIDA}"
        )


def fechar_promo(page):
    """Fecha as duas peças da campanha da temporada (BEE BLACK, 50% OFF).

    São duas, e nenhuma delas é o NPS nem o banner que o `limpar_tela` conhece: uma
    **faixa** no topo, cujo × tem `aria-label="Fechar por 48 horas"`, e uma **modal** que
    abre sozinha e cobre a tela inteira, cujo botão de fechar se chama `Close`. Enquanto a
    modal está aberta, o fundo escuro dela engole todo clique — e o erro aparece longe,
    como "elemento não encontrado" três passos depois.
    """
    barra = page.locator('button[aria-label="Fechar por 48 horas"]')
    if barra.count():
        try:
            barra.first.click(timeout=2000)
            page.wait_for_timeout(600)
            print("faixa de campanha do topo fechada")
        except Exception as err:
            print("AVISO: a faixa de campanha do topo não fechou:", err)

    promo = page.locator('[role="dialog"]').filter(has_text="PARA SEMPRE")
    if not promo.count():
        return
    for _ in range(3):
        fechar = promo.last.get_by_role("button", name="Close")
        if not fechar.count():
            fechar = promo.last.locator("button:has(svg.lucide-x)")
        if not fechar.count():
            print("AVISO: modal de campanha sem botão de fechar reconhecível")
            return
        try:
            fechar.last.click(timeout=2500)
        except Exception as err:
            print("AVISO: não consegui fechar a modal de campanha:", err)
            return
        page.wait_for_timeout(900)
        if not page.locator('[role="dialog"]').filter(has_text="PARA SEMPRE").count():
            print("modal de campanha fechada")
            return
    print("AVISO: a modal de campanha continua aberta")


def preparar(page, rota: str):
    page.goto(f"{PAINEL}{rota}", wait_until="domcontentloaded")
    after_click(page, 9000)
    fechar_promo(page)
    limpar_tela(page)
    page.wait_for_timeout(1200)


def descansar(page):
    """Sem foco e com o ponteiro longe: botão com hover pintado estraga a captura."""
    page.evaluate("() => document.activeElement && document.activeElement.blur()")
    page.mouse.move(60, 820)
    page.wait_for_timeout(700)


def tirar(page, nome):
    page.screenshot(path=str(PURAS / nome))
    print("pura:", nome)


def impressoras(page, s: dict) -> list:
    st, lista = api_get(
        page, f"/api/empresa2/impressorasUsuario/{s['empresaID']}/{s['usuarioID']}"
    )
    if st != 200:
        raise SystemExit(f"impressorasUsuario falhou: {st} {lista}")
    return lista if isinstance(lista, list) else []


def abrir_avancadas(page):
    """Expande *Configurações avançadas* e devolve o rótulo **Impressora Caixa**.

    O botão é um alterna: clicar quando já está aberto fecha de novo. Então o estado se
    decide pelo rótulo, não pelo botão.
    """
    rotulo = page.get_by_text("Impressora Caixa", exact=True)
    if not rotulo.count():
        avancadas = page.get_by_role("button", name="Configurações avançadas")
        if avancadas.count():
            avancadas.first.click()
            page.wait_for_timeout(1500)
        rotulo = page.get_by_text("Impressora Caixa", exact=True)
    if not rotulo.count():
        return None
    alvo = rotulo.first
    alvo.evaluate("el => el.scrollIntoView({ block: 'center' })")
    page.wait_for_timeout(600)
    return alvo


def select_da_caixa(rotulo):
    """O select que fica junto do rótulo *Impressora Caixa* — nunca o de cima.

    Os três contextos do cartão (delivery, presencial e caixa) têm a mesma marcação, e
    um seletor largo pega sempre o primeiro. Daí a subida só até o `div` do próprio campo.
    """
    return rotulo.locator(
        "xpath=ancestor::div[contains(@class,'flex-col') and contains(@class,'gap-2')][1]"
        "//button[@role='combobox']"
    ).first


def impressora_caixa_na_tela(page) -> str:
    """O que o select *Impressora Caixa* está mostrando.

    O `config_cache` do navegador não serve para conferir isto: ele é gravado
    comprimido e cifrado (`configCache.ts`), então ler o `localStorage` na mão devolve
    lixo. Quem diz a verdade é a tela.
    """
    rotulo = abrir_avancadas(page)
    if rotulo is None:
        return "(select não encontrado)"
    return select_da_caixa(rotulo).inner_text()


def log_gaveta(page, s: dict, dias: int = 30) -> list:
    fim = date.today().isoformat()
    inicio = (date.today() - timedelta(days=dias)).isoformat()
    st, log = api_get(
        page, f"/api/empresa2/log/{s['empresaID']}/{s['usuarioID']}?dataInicio={inicio}&dataFim={fim}"
    )
    linhas = log if isinstance(log, list) else []
    return [l for l in linhas if l.get("tipo") == "Gaveta de Dinheiro"]


# ------------------------------------------------------------------ estado / limpeza

def cmd_estado(page, s: dict):
    print("Impressora Caixa na tela:", impressora_caixa_na_tela(page))
    for i in impressoras(page, s):
        print(f"  {i['satImpressao']:>6}  {str(i.get('impressoraDefault')):<24}"
              f" modelo={i.get('acbrModelo')}  gavetaAtiva={i.get('gavetaAtiva')!r}")
    for l in log_gaveta(page, s):
        print("  log:", l["dataHora"], "|", l.get("registro"), "|", l.get("depois"))


def abrir_edicao(page, nome: str):
    """Abre a edição da impressora pelo lápis da linha dela, na tabela de cadastradas."""
    linha = page.locator("tr").filter(has_text=nome).first
    linha.locator("button:has(svg.lucide-pencil)").first.click()
    after_click(page, 4000)
    fechar_promo(page)
    limpar_tela(page)
    return page.locator('[role="dialog"]').filter(has_text="Gaveta de Dinheiro").last


def card_gaveta(dlg):
    return dlg.locator("div").filter(has_text="Esta impressora tem gaveta de dinheiro ligada").last


def ligar_gaveta(page, ligada: bool):
    """Liga ou desliga a chave da gaveta e salva. Devolve o estado que ficou gravado."""
    preparar(page, "/impressao")
    dlg = abrir_edicao(page, IMPRESSORA)
    chave = card_gaveta(dlg).locator('[role="switch"]').first
    chave.scroll_into_view_if_needed()
    page.wait_for_timeout(500)
    estado = chave.get_attribute("data-state")
    print("chave da gaveta antes:", estado)
    if (estado == "checked") != ligada:
        chave.click()
        page.wait_for_timeout(900)
        print("chave da gaveta depois do clique:", chave.get_attribute("data-state"))
    dlg.get_by_role("button", name="SALVAR").first.click()
    after_click(page, 6000)


def cmd_limpar(page, s: dict):
    ligar_gaveta(page, False)
    preparar(page, "/impressao")
    escolher_impressora_caixa(page, None)
    print("depois da limpeza:")
    cmd_estado(page, s)


# ---------------------------------------------------------------------- capturas

def cap_lista(page):
    """01: onde o cadastro da impressora fica, e o lápis que abre a edição."""
    preparar(page, "/impressao")
    page.get_by_text("Impressoras Cadastradas").first.scroll_into_view_if_needed()
    descansar(page)
    tirar(page, "01-impressoras-cadastradas.png")


def cap_card(page):
    """02: o card Gaveta de Dinheiro com a chave ligada e o TESTAR GAVETA habilitado."""
    preparar(page, "/impressao")
    dlg = abrir_edicao(page, IMPRESSORA)
    card = card_gaveta(dlg)
    chave = card.locator('[role="switch"]').first
    chave.scroll_into_view_if_needed()
    page.wait_for_timeout(600)
    if chave.get_attribute("data-state") != "checked":
        chave.click()
        page.wait_for_timeout(1000)
    descansar(page)
    caixa = card.bounding_box()
    print("card da gaveta em", caixa)
    tirar(page, "02-card-gaveta-dinheiro.png")
    dlg.get_by_role("button", name="SALVAR").first.click()
    after_click(page, 6000)


def escolher_impressora_caixa(page, nome: str | None = None):
    """Escolhe a **Impressora Caixa** do usuário — a que abre a gaveta.

    A gaveta não herda a impressora padrão: `useGavetaDinheiro` lê só o
    `caixaPrinterCupom`. Deixar em *Impressora padrão* imprime o cupom e não abre gaveta.
    `nome=None` devolve o campo para *Impressora padrão*, que é o estado original.
    """
    rotulo = abrir_avancadas(page)
    if rotulo is None:
        raise SystemExit("não achei o campo Impressora Caixa")
    select_da_caixa(rotulo).click()
    page.wait_for_timeout(1400)
    opcao = page.get_by_role("option", name=nome if nome else "Impressora padrão")
    opcao.first.click()
    after_click(page, 5000)


def cap_minha(page):
    """03: a Impressora Caixa do usuário, já apontando para a impressora da gaveta.

    A lista aberta não serve de foto: o Radix abre o painel **para cima** quando o campo
    está perto do fim da tela, e ele cobre justamente o rótulo que a seta precisa marcar.
    """
    preparar(page, "/impressao")
    escolher_impressora_caixa(page, IMPRESSORA)
    rotulo = abrir_avancadas(page)
    print("Impressora Caixa depois de escolher:", select_da_caixa(rotulo).inner_text())
    descansar(page)
    tirar(page, "03-impressora-caixa.png")


def cap_caixa(page):
    """04: o botão ABRIR GAVETA, dentro do caixa aberto."""
    preparar(page, "/caixa")
    linha = page.locator("tr").filter(has_text="ABERTO").first
    linha.locator("button:has(svg.lucide-search)").first.click()
    after_click(page, 9000)
    fechar_promo(page)
    limpar_tela(page)
    botao = page.get_by_role("button", name="ABRIR GAVETA")
    print("botão ABRIR GAVETA na tela:", botao.count())
    if not botao.count():
        raise SystemExit(
            "o botão não apareceu: confira gavetaAtiva da impressora e a Impressora Caixa "
            "(o cache de impressoras dura 24 h e só o Sair/entrar o limpa)"
        )
    botao.first.scroll_into_view_if_needed()
    descansar(page)
    tirar(page, "04-caixa-abrir-gaveta.png")


def cap_teste(page, s: dict):
    """O que o TESTAR GAVETA responde **nesta máquina**, que não tem impressora.

    Aqui o desfecho é sempre o mesmo: o servidor de impressão local não existe, então sai
    a mensagem de servidor indisponível. É a prova de duas coisas que o manual afirma — a
    autorização de gerente acontece antes do comando, e **falha também fica registrada**.
    Nada nesta máquina pode produzir a mensagem de sucesso, e nada aqui a simula.
    """
    preparar(page, "/impressao")
    dlg = abrir_edicao(page, IMPRESSORA)
    dlg.get_by_role("button", name="TESTAR GAVETA").first.click()
    page.wait_for_timeout(3000)
    senha = page.locator('[role="dialog"]').filter(has_text="senha do gerente")
    print("pediu senha de gerente:", senha.count() > 0)
    page.wait_for_timeout(5000)
    avisos = page.locator("[data-sonner-toast]").all_inner_texts()
    print("avisos na tela:", avisos)
    tirar(page, "99-teste-sem-servidor.png")
    for l in log_gaveta(page, s, dias=1):
        print("  log de hoje:", l["dataHora"], "|", l.get("registro"), "|", l.get("depois"),
              "| gerente:", l.get("funcionarioGerente"), "| motivo:", l.get("motivo"))


def cap_historico(page, s: dict):
    """05: a linha que a abertura deixa no Histórico Alteração."""
    preparar(page, "/historico-alteracoes")
    busca = page.get_by_placeholder("Buscar...")
    if busca.count():
        busca.first.fill("Gaveta")
        after_click(page, 4000)
    descansar(page)
    tirar(page, "05-historico-gaveta.png")
    for l in log_gaveta(page, s):
        print("  log:", l["dataHora"], "|", l.get("registro"), "|", l.get("depois"),
              "| gerente:", l.get("funcionarioGerente"))


def medir(page, rotulo: str, alvo):
    """Imprime a caixa do elemento **em pixel da pura**, para o `annotate.py` usar.

    A captura sai com `device_scale_factor=1.5`, então o que o navegador mede em CSS
    vale 1,5 vez na imagem. Medir assim evita a estimativa no olho, que foi o que mais
    deu retrabalho de seta nos manuais anteriores.
    """
    if not alvo.count():
        print(f"  {rotulo:<34} (não está na tela)")
        return
    c = alvo.first.bounding_box()
    if not c:
        print(f"  {rotulo:<34} (sem caixa)")
        return
    e = {k: round(v * 1.5) for k, v in c.items()}
    print(f"  {rotulo:<34} x {e['x']}..{e['x'] + e['width']}  "
          f"y {e['y']}..{e['y'] + e['height']}  centro ({e['x'] + e['width'] // 2}, "
          f"{e['y'] + e['height'] // 2})")


def cmd_medir(page, s: dict):
    preparar(page, "/impressao")
    print("/impressao")
    medir(page, "menu Impressão", page.get_by_role("button", name="Impressão", exact=True))
    medir(page, "card Impressoras Cadastradas",
          page.get_by_text("Impressoras Cadastradas").first.locator("xpath=ancestor::div[3]"))
    linha = page.locator("tr").filter(has_text=IMPRESSORA).first
    medir(page, "linha da impressora", linha)
    medir(page, "lápis da linha", linha.locator("button:has(svg.lucide-pencil)"))
    rotulo = abrir_avancadas(page)
    if rotulo is not None:
        medir(page, "rótulo Impressora Caixa", rotulo)
        medir(page, "select Impressora Caixa", select_da_caixa(rotulo))
        medir(page, "link configurações avançadas",
              page.get_by_role("button", name="configurações avançadas"))
        medir(page, "card Impressora do meu usuário",
              page.get_by_text("Impressora do meu usuário").first.locator("xpath=ancestor::div[2]"))

    print("\nmodal de edição da impressora")
    dlg = abrir_edicao(page, IMPRESSORA)
    medir(page, "modal", dlg)
    card = card_gaveta(dlg)
    medir(page, "card Gaveta de Dinheiro", card)
    medir(page, "chave da gaveta", card.locator('[role="switch"]'))
    medir(page, "texto do cabo DK", card.locator("p"))
    medir(page, "TESTAR GAVETA", dlg.get_by_role("button", name="TESTAR GAVETA"))
    medir(page, "SALVAR", dlg.get_by_role("button", name="SALVAR"))
    medir(page, "campo Modelo", dlg.get_by_text("Modelo", exact=True))
    dlg.get_by_role("button", name="CANCELAR").first.click()
    page.wait_for_timeout(1500)

    print("\n/caixa")
    preparar(page, "/caixa")
    linha = page.locator("tr").filter(has_text="ABERTO").first
    linha.locator("button:has(svg.lucide-search)").first.click()
    after_click(page, 9000)
    fechar_promo(page)
    limpar_tela(page)
    modal = page.locator('[role="dialog"]').filter(has_text="ABRIR GAVETA").last
    medir(page, "modal do caixa", modal)
    for nome in ("SANGRIA", "ACRÉSCIMO", "ABRIR GAVETA", "FECHAR CAIXA"):
        medir(page, f"botão {nome}", modal.get_by_role("button", name=nome))

    print("\n/historico-alteracoes")
    preparar(page, "/historico-alteracoes")
    busca = page.get_by_placeholder("Buscar...")
    medir(page, "campo de busca", busca)
    busca.first.fill("Gaveta")
    after_click(page, 4000)
    medir(page, "tabela", page.locator("table"))
    medir(page, "1ª linha", page.locator("table tbody tr").first)
    medir(page, "etiqueta Gaveta de Dinheiro",
          page.locator("table tbody tr").first.get_by_text("Gaveta de Dinheiro"))
    medir(page, "coluna Depois (1ª linha)",
          page.locator("table tbody tr").first.locator("td").nth(6))
    medir(page, "cabeçalho Depois", page.locator("th").filter(has_text="Depois"))


def cmd_capturar(page, s: dict, passos: set[str]):
    if "lista" in passos:
        cap_lista(page)
    if "card" in passos:
        cap_card(page)
    if "minha" in passos:
        cap_minha(page)
    if "caixa" in passos:
        cap_caixa(page)
    if "teste" in passos:
        cap_teste(page, s)
    if "historico" in passos:
        cap_historico(page, s)


if __name__ == "__main__":
    comando = sys.argv[1] if len(sys.argv) > 1 else "estado"
    with sync_playwright() as p:
        browser, ctx, page = abrir(p, "/impressao")
        s = sessao(page)
        s["usuario"] = s.get("usuario") or "Principal"
        conferir_alvo(s)
        fechar_promo(page)
        print("SESSAO", {k: v for k, v in s.items() if k != "token"}, "\n")
        if comando == "estado":
            cmd_estado(page, s)
        elif comando == "capturar":
            cmd_capturar(page, s, set(sys.argv[2:]) or
                         {"lista", "card", "minha", "caixa", "teste", "historico"})
        elif comando == "medir":
            cmd_medir(page, s)
        elif comando == "limpar":
            cmd_limpar(page, s)
        else:
            print("comando desconhecido:", comando)
        browser.close()

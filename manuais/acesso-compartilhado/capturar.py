"""Captura as duas telas do #135 que o material do dono não tem.

O material recebido (`material-recebido/`) traz mockups e e-mails renderizados para tudo o
que depende de estado que só se cria **convidando gente de verdade** — e convidar dispara
e-mail para o endereço digitado. Então este script fotografa apenas o que é seguro:

1. **onde a aba mora** — Configuração → Usuários, aba *Acessos compartilhados*, com a lista
   vazia da empresa de testes (o material não mostra o caminho, e é a primeira dúvida);
2. **o diálogo Convidar pessoa de verdade**, preenchido com o elenco fictício do material e
   com os grupos de acesso reais da empresa de testes.

**Este script nunca clica em CONFIRMAR.** É a técnica do ensaio da casa: preencher, mirar,
fotografar e sair pelo CANCELAR. Nada é gravado, nenhum e-mail sai, e a lista continua
vazia — o `estado` confere isso pela API antes e depois.

Comandos:

    python3 capturar.py estado      # o que a API devolve hoje (só leitura)
    python3 capturar.py capturar    # as duas puras
    python3 capturar.py medir       # caixa dos elementos, em pixel da pura
    python3 capturar.py smoke       # NÃO RODE: ver o aviso no próprio comando
    python3 capturar.py limpar      # encerra o que o smoke criou (lista branca + sentinela)
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "painel-entregador"))

from playwright.sync_api import sync_playwright  # noqa: E402

from beefood import (  # noqa: E402
    LOGIN_EMAIL, abrir, after_click, api_get, api_post, limpar_tela, sessao,
)

PURAS = Path(__file__).parent / "imagens-puras"
ROTA = "/usuarios?tab=acessos-compartilhados"

# Trava: a empresa de testes, e só ela.
EMPRESA_PERMITIDA = 38311
FILIAL_PERMITIDA = 39202

# Elenco fictício do material do dono (`material-recebido/telas.md`). Não inventar outro:
# o manual conta uma história só, e as imagens do material usam este elenco.
CONVIDADA = {"email": "maria@agenciasabor.com.br", "nome": "Maria Souza"}

# Sentinela do smoke teste: só linha com este nome pode ser encerrada pelo `limpar`.
NOME_SMOKE = "Teste Acesso Compartilhado"
GRUPO = "Acesso Funcionário"


def conferir_empresa(s: dict):
    if s["empresaID"] != EMPRESA_PERMITIDA or s["filialID"] != FILIAL_PERMITIDA:
        raise SystemExit(f"empresa/filial fora da sandbox: {s['empresaID']}/{s['filialID']}")


def fechar_promo(page):
    """Fecha a campanha da vez. O modal promocional cobre a tela com um fundo preto que
    engole todo clique, e o erro aparece longe — ver a memória geral do #55."""
    barra = page.locator('button[aria-label="Fechar por 48 horas"]')
    if barra.count():
        try:
            barra.first.click(timeout=1500)
            page.wait_for_timeout(500)
        except Exception:
            pass
    for _ in range(3):
        promo = page.locator('[role="dialog"]').filter(has_text="PARA SEMPRE")
        if not promo.count():
            break
        try:
            promo.last.get_by_role("button", name="Close").first.click(timeout=1500)
            page.wait_for_timeout(600)
        except Exception:
            break


def preparar(page):
    fechar_promo(page)
    limpar_tela(page)
    after_click(page, 2500)


def lista_da_api(page, s: dict):
    st, dados = api_get(page, f"/api/empresa2/convidados/{s['empresaID']}/{s['usuarioID']}")
    if not isinstance(dados, dict):
        return st, [], []
    return st, dados.get("convidados") or [], dados.get("gruposAcesso") or []


def cmd_estado(page, s: dict):
    st, convidados, grupos = lista_da_api(page, s)
    print(f"API /convidados -> {st}")
    print(f"  acessos compartilhados: {len(convidados)}")
    for c in convidados:
        print(f"    {c.get('nome')} <{c.get('email')}> ativo={c.get('ativo')} "
              f"contaAtivada={c.get('contaAtivada')} grupo={c.get('grupoAcessoDescricao')}")
    print(f"  grupos de acesso disponíveis: {[g.get('descricao') for g in grupos]}")
    return convidados


def abrir_dialogo(page):
    """Abre o diálogo Convidar pessoa e o devolve. Não envia nada."""
    page.get_by_role("button", name="Convidar pessoa").first.click()
    after_click(page, 2500)
    return page.locator('[role="dialog"]').filter(has_text="Convidar pessoa").last


def preencher(dlg, page, abrir_select: bool = False):
    dlg.get_by_label("E-mail").fill(CONVIDADA["email"])
    dlg.get_by_label("Nome").fill(CONVIDADA["nome"])
    page.wait_for_timeout(400)
    dlg.get_by_role("combobox", name="Grupo de acesso").click()
    page.wait_for_timeout(900)
    if abrir_select:
        return
    page.get_by_role("option", name=GRUPO).first.click()
    page.wait_for_timeout(900)
    # Sem isto o select fica com o anel vermelho de foco na foto (lição do #131).
    page.evaluate("() => document.activeElement && document.activeElement.blur()")
    page.mouse.move(40, 700)
    page.wait_for_timeout(600)


def cancelar(dlg, page):
    dlg.get_by_role("button", name="CANCELAR").first.click()
    after_click(page, 1500)


def cmd_capturar(page, s: dict):
    PURAS.mkdir(exist_ok=True)
    antes = cmd_estado(page, s)

    page.screenshot(path=str(PURAS / "01-aba-acessos-compartilhados.png"))
    print("pura: 01-aba-acessos-compartilhados.png")

    dlg = abrir_dialogo(page)
    preencher(dlg, page)
    page.screenshot(path=str(PURAS / "02-convidar-pessoa.png"))
    print("pura: 02-convidar-pessoa.png")
    cancelar(dlg, page)

    depois = cmd_estado(page, s)
    print(f"\nensaio: {len(antes)} acesso(s) antes, {len(depois)} depois — "
          f"{'nada foi gravado' if len(antes) == len(depois) else 'ATENÇÃO: a lista mudou'}")


def cmd_smoke(page, s: dict):
    """Pergunta à API o que ela faz com um e-mail que **já tem conta** no BeeFood.

    O material do dono conta o fluxo direto ("confirma e o acesso é liberado na hora"), mas
    o front tem um caminho a mais: o `DialogConfirmarContaExistente`, disparado por um 409
    com `precisaConfirmar`. Qual dos dois é o de verdade muda o passo a passo do manual.

    ⚠️ **NÃO RODE DE NOVO COM O E-MAIL DO LOGIN.** Rodado uma vez, em 05/12/2026, e o
    resultado está no `fluxo-codigo.md`: o servidor **não** devolve 409 — ele responde 200,
    cria o acesso e manda o e-mail. Com o e-mail usado aqui (o próprio login da empresa de
    testes, escolhido porque com certeza tem conta), esse convite mais o `limpar` que veio
    depois **desativaram o usuário**, e o login do painel parou de funcionar para toda a
    casa. O detalhe inteiro está na `MEMORIA.md`.

    Ficou no repositório porque é a prova do que foi medido, e porque a trava vale de
    lição: para repetir é preciso `VALENDO=1` **e** um e-mail que ninguém use para entrar.
    """
    if os.environ.get("VALENDO") != "1":
        raise SystemExit(
            "ensaio: este comando grava e já quebrou o login da conta de testes uma vez.\n"
            "Leia a MEMORIA.md. Para repetir, troque o e-mail por um que ninguém usa para\n"
            "entrar e rode com VALENDO=1."
        )
    _, antes, grupos = lista_da_api(page, s)
    if not grupos:
        raise SystemExit("sem grupo de acesso na empresa de testes — não dá para perguntar")
    grupo = grupos[0]
    print(f"antes: {len(antes)} acesso(s). Grupo usado: {grupo.get('descricao')}")
    corpo = {
        "email": LOGIN_EMAIL,
        "nome": NOME_SMOKE,
        "grupoAcessoID": grupo.get("grupoAcessoID"),
    }
    st, resp = api_post(page, f"/api/empresa2/convidado/{s['empresaID']}/{s['usuarioID']}", corpo)
    print(f"POST /convidado (sem confirmarExistente) -> {st}")
    print(f"  {resp}")
    _, depois, _ = lista_da_api(page, s)
    print(f"depois: {len(depois)} acesso(s) — "
          f"{'nada foi gravado' if len(antes) == len(depois) else 'ATENÇÃO: a lista mudou'}")


def cmd_limpar(page, s: dict):
    """Encerra os acessos que o `smoke` criou — e só eles.

    A lista branca é dupla: o e-mail tem de ser o login da sandbox **e** o nome tem de ser
    a sentinela `NOME_SMOKE`. Qualquer linha diferente é ignorada em voz alta. Encerrar não
    apaga a linha (o sistema não apaga ninguém, de propósito), então o que sobra é uma
    linha com o selo *Acesso revogado* — e é por isso que a sandbox não volta a ter a lista
    vazia da pura 01.
    """
    _, convidados, _ = lista_da_api(page, s)
    for c in convidados:
        alvo = c.get("email") == LOGIN_EMAIL and c.get("nome") == NOME_SMOKE and c.get("ativo")
        if not alvo:
            print(f"  ignorado: {c.get('nome')} <{c.get('email')}> ativo={c.get('ativo')}")
            continue
        st, resp = api_post(
            page,
            f"/api/empresa2/convidado/revogar/{s['empresaID']}/{s['usuarioID']}",
            {"convidadoUsuarioID": c.get("usuarioID")},
        )
        print(f"  revogado {c.get('nome')} grupo={c.get('grupoAcessoDescricao')} -> {st} {resp}")
    cmd_estado(page, s)


def medir(page, rotulo: str, alvo):
    """Caixa do elemento em pixel da pura (a captura usa device_scale_factor=1.5)."""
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
    print("aba Acessos compartilhados")
    medir(page, "menu Usuários", page.get_by_role("button", name="Usuários", exact=True))
    medir(page, "aba Acessos compartilhados",
          page.get_by_role("tab", name="Acessos compartilhados"))
    medir(page, "botão Convidar pessoa (topo)",
          page.get_by_role("button", name="Convidar pessoa").first)
    medir(page, "estado vazio",
          page.get_by_text("Ninguém tem acesso compartilhado a esta empresa"))
    medir(page, "botão Convidar pessoa (centro)",
          page.get_by_role("button", name="Convidar pessoa").last)
    medir(page, "botão Atualizar acessos", page.get_by_role("button", name="Atualizar acessos"))

    print("\ndiálogo Convidar pessoa")
    dlg = abrir_dialogo(page)
    preencher(dlg, page)
    medir(page, "diálogo", dlg)
    medir(page, "campo E-mail", dlg.get_by_label("E-mail"))
    medir(page, "campo Nome", dlg.get_by_label("Nome"))
    medir(page, "campo Telefone", dlg.get_by_label("Telefone (opcional)"))
    medir(page, "select Grupo de acesso", dlg.get_by_role("combobox", name="Grupo de acesso"))
    medir(page, "ajuda do grupo", dlg.get_by_text("Se nenhum grupo servir"))
    medir(page, "aviso da empresa inteira", dlg.get_by_text("Este acesso vale para a empresa"))
    medir(page, "botão CONFIRMAR", dlg.get_by_role("button", name="CONFIRMAR"))
    medir(page, "botão CANCELAR", dlg.get_by_role("button", name="CANCELAR"))
    cancelar(dlg, page)


def main():
    comando = sys.argv[1] if len(sys.argv) > 1 else "estado"
    with sync_playwright() as p:
        browser, ctx, page = abrir(p, ROTA)
        try:
            s = sessao(page)
            print("SESSAO", {k: s[k] for k in ("empresaID", "filialID", "usuarioID", "usuario")}, "\n")
            conferir_empresa(s)
            preparar(page)
            if comando == "estado":
                cmd_estado(page, s)
            elif comando == "capturar":
                cmd_capturar(page, s)
            elif comando == "medir":
                cmd_medir(page, s)
            elif comando == "smoke":
                cmd_smoke(page, s)
            elif comando == "limpar":
                cmd_limpar(page, s)
            else:
                raise SystemExit(f"comando desconhecido: {comando}")
        finally:
            browser.close()


if __name__ == "__main__":
    main()

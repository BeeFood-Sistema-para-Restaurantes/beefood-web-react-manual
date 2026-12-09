"""Sessão autenticada no portal da Toqan (IA do iFood), para as capturas.

O portal entra por **iFood Parceiros** (Keycloak), e o caminho tem quatro paradas que
aparecem em ordem variável: *clique e segure* (anti-robô), senha, **código de 6 dígitos
por e-mail** e a autorização *Autorizar acesso ao Toqan para Parceiros*.

Por isso o login aqui é um **laço que olha a tela e decide**, em vez de uma sequência fixa.

O código de 2 etapas chega no e-mail do dono: o script escreve `PEDI O CODIGO` no log e
espera o arquivo `/tmp/toqan-codigo.txt`, que o agente grava depois de ler o e-mail.

A conta é de **produção** (portal do parceiro do dono): usuário em `TOQAN_USUARIO`, senha em
`TOQAN_SENHA` e sessão em `/tmp/toqan-storage.json`. Nada disso entra no repositório — o
repositório é público, e aqui não é conta de sandbox descartável como a do BeeFood.
"""
from __future__ import annotations

import os
import time
from pathlib import Path

PORTAL = "https://portal.restaurantes.toqan.com.br"
STATE = Path("/tmp/toqan-storage.json")
CODIGO = Path("/tmp/toqan-codigo.txt")
ESPERA = 5000


def esperar(page, ms: int = ESPERA):
    page.wait_for_timeout(ms)


def clicar(page, *nomes):
    for nome in nomes:
        b = page.get_by_role("button", name=nome)
        if b.count() and b.first.is_visible():
            b.first.click()
            return nome
    return None


def _segurar_botao(page, segundos=9):
    """O desafio anti-robô do iFood é um botão de 'clique e segure'."""
    for f in page.frames:
        try:
            alvo = f.locator("#px-captcha, [id*=px-captcha], button, div[role=button]").first
            if alvo.count() and alvo.is_visible():
                box = alvo.bounding_box()
                if box and box["width"] > 40:
                    page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
                    page.mouse.down()
                    page.wait_for_timeout(segundos * 1000)
                    page.mouse.up()
                    return True
        except Exception:
            continue
    return False


def _codigo_do_email(page) -> str:
    CODIGO.unlink(missing_ok=True)
    print("PEDI O CODIGO — grave os 6 digitos em /tmp/toqan-codigo.txt", flush=True)
    for _ in range(72):
        if CODIGO.exists() and CODIGO.read_text().strip():
            return CODIGO.read_text().strip()
        time.sleep(5)
    raise RuntimeError("o codigo de 2 etapas nao chegou")


def login(page, voltas=14):
    """Atravessa o login do iFood até cair no portal da Toqan."""
    for _ in range(voltas):
        esperar(page, 6000)
        url, texto = page.url, page.inner_text("body")

        if "toqan.com.br" in url and "auth." not in url and "login" not in url:
            return

        if "robô" in texto or "não é um robô" in texto:
            _segurar_botao(page)
            continue

        if "Autorizar acesso ao Toqan" in texto:
            clicar(page, "Continuar")
            continue

        senha_campo = page.locator("input[type=password]:visible")
        if senha_campo.count():
            senha = os.environ.get("TOQAN_SENHA")
            if not senha:
                raise RuntimeError("defina TOQAN_SENHA")
            senha_campo.first.fill(senha)  # o campo de usuário vem travado aqui
            clicar(page, "Continuar", "Entrar")
            continue

        if "código de 6 dígitos" in texto:
            codigo = _codigo_do_email(page)
            campos = page.locator("input:visible")
            if campos.count() == len(codigo):
                for i, d in enumerate(codigo):
                    campos.nth(i).fill(d)
            else:
                campos.first.fill(codigo)
            esperar(page, 1500)
            clicar(page, "Continuar", "Confirmar")
            continue

        if "2 etapas" in texto:
            clicar(page, "Continuar")
            continue

        campo = page.locator("input[name=username]:visible")
        if campo.count() and campo.first.is_enabled():
            usuario = os.environ.get("TOQAN_USUARIO")
            if not usuario:
                raise RuntimeError("defina TOQAN_USUARIO com o login do iFood Parceiros")
            campo.first.fill(usuario)
            clicar(page, "Continuar")
            continue

    raise RuntimeError(f"login nao concluiu; parei em {page.url}")


def fechar_assistente(page, voltas=6):
    """O convite para cadastrar o WhatsApp volta em **toda** sessão e trava os cliques.

    É um `<dialog aria-modal>` (`ifood-onboarding-whatsapp-overlay`): enquanto ele está
    aberto, qualquer clique na lista morre em *subtree intercepts pointer events*.
    """
    for _ in range(voltas):
        dialogo = page.locator('dialog[open][aria-modal="true"]')
        if not dialogo.count():
            return
        texto = dialogo.first.inner_text()
        if "WhatsApp" in texto:
            clicar(page, "Adicionar depois")
        else:
            clicar(page, "Continuar", "Concluir", "Começar", "Fechar")
        esperar(page, 3000)


def limpar_tela(page):
    """Esconde widget de chat/suporte que flutua sobre o conteúdo."""
    page.add_style_tag(
        content="""
        div[class*="fixed"][class*="bottom"]:not([class*="w-full"]) { display: none !important }
        iframe[title*="chat" i] { display: none !important }
        """
    )
    esperar(page, 500)


def abrir(p, rota="/connections", viewport=(1440, 900), escala=1.5):
    """Abre o navegador já logado no portal. Devolve (browser, context, page)."""
    browser = p.chromium.launch(
        headless=False,  # o desafio anti-robô do iFood não passa em headless
        env={**os.environ, "LANG": "pt_BR.UTF-8"},
        args=["--disable-blink-features=AutomationControlled"],
    )
    ctx = browser.new_context(
        viewport={"width": viewport[0], "height": viewport[1]},
        device_scale_factor=escala,
        locale="pt-BR",
        timezone_id="America/Sao_Paulo",
        user_agent=("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"),
        storage_state=str(STATE) if STATE.exists() else None,
    )
    page = ctx.new_page()
    page.goto(PORTAL + rota, wait_until="domcontentloaded")
    login(page)
    esperar(page, 6000)
    fechar_assistente(page)
    limpar_tela(page)
    ctx.storage_state(path=str(STATE))
    return browser, ctx, page

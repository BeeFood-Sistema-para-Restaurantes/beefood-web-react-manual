"""Importa para `imagens-puras/` os prints publicados na documentação de API.

As telas deste manual são do ChatGPT, do Claude e da tela de consentimento do
BeeFood. Nenhuma delas abre no Cloud Agent: as duas primeiras pedem conta nos
assistentes, e a terceira só renderiza com uma sessão de lojista ativa. Os prints
já existem, feitos pela própria BeeFood para as páginas de
`docs.beefood.app/docs/mcp`, e é deles que o manual vive.

O que o script faz é só buscar o arquivo publicado, reescrever o PNG com o Pillow
(o CDN entrega bytes que o Pillow abre mas não aceita reabrir) e gravar com o nome
numerado do manual. Sem rede, mantém a pura já versionada e avisa.

Os prints foram tirados na conta de teste `BeeFood3 - Manual`: não há nome, telefone
nem e-mail de cliente em nenhum deles, então nada é coberto. Rodar da pasta do
manual: `python3 importar.py`.
"""

import io
import os
import urllib.error
import urllib.request

from PIL import Image

SRC = "imagens-puras"
BASE = "https://docs.beefood.app/__l5e/assets-v1"

# (nome na pura, id do asset, nome do arquivo publicado)
IMAGENS = [
    ("01-chatgpt-menu-plugins.png", "3a933956-324c-4222-ab69-f55eb7ce88ab", "chatgpt-01-menu-plugins.png"),
    ("02-chatgpt-adicionar-servidor-mcp.png", "e46ea4e3-c070-413b-a6a0-3d6e9b0bfd15", "chatgpt-02-adicionar-servidor-mcp.png"),
    ("03-chatgpt-formulario.png", "868a0d3f-ba61-47ce-968f-55ba6d269249", "chatgpt-03-formulario-mcp.png"),
    ("04-chatgpt-continuar-em-beefood.png", "321d6b22-1b73-4295-944e-aeff85b83c87", "chatgpt-04-continuar-em-beefood.png"),
    ("05-conectar-com-beefood.png", "126285ee-5428-49c9-a58c-5b915af0845a", "chatgpt-06-permissoes.png"),
    ("06-chatgpt-resposta.png", "5b05b919-3be9-4db5-bf24-e7bed80ed6b2", "chatgpt-09-resposta-pedidos.png"),
    ("07-claude-conectores.png", "67a75716-045a-4d73-9f55-87d813ddc5db", "claude-02-adicionar-conector.png"),
    ("08-claude-nome-e-url.png", "617e4036-6c37-42e4-ba78-ac1ff610e583", "claude-03-nome-url.png"),
    ("09-claude-autenticacao.png", "99e50002-d403-4d2a-8c3a-8ee0cdf993d4", "claude-04-autenticacao.png"),
    ("10-claude-vincular.png", "f8c15ee6-4189-49f6-adf1-c01bb2a5b532", "claude-05-vincular.png"),
    ("11-claude-permissoes-ferramentas.png", "138057f5-fba1-4f37-8763-732f76a33f4f", "claude-08-permissoes-ferramentas.png"),
    ("12-claude-resposta.png", "a61009a2-9395-4e2b-a487-aeb4a3cc0776", "claude-10-resposta-pedidos.png"),
]


def baixar(url):
    # O CDN responde 403 para o agente padrão do urllib.
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (manual BeeFood)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    os.makedirs(SRC, exist_ok=True)
    for destino, asset, publicado in IMAGENS:
        caminho = os.path.join(SRC, destino)
        url = f"{BASE}/{asset}/{publicado}"
        try:
            bruto = baixar(url)
        except (urllib.error.URLError, TimeoutError) as e:
            existe = "mantida" if os.path.exists(caminho) else "AUSENTE"
            print(f"-- {destino}: sem rede ({e}); pura {existe}")
            continue
        img = Image.open(io.BytesIO(bruto)).convert("RGB")
        img.save(caminho)
        print(f"OK {destino} {img.size[0]}x{img.size[1]} <- {publicado}")


if __name__ == "__main__":
    main()

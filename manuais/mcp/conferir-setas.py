"""Confere, neste manual, se o texto e as setas falam a mesma coisa.

Duas perguntas:

* toda seta **desenhada** pelo `annotate.py` é **citada** no `.md`?
* todo número **citado** no `.md` existe como seta **naquela** imagem?

A convenção da casa diz que o número aparece em duas posições, e só nessas: `(N)` no
parágrafo imediatamente **antes** da imagem, ou na tabela imediatamente **depois** dela.
A busca da tabela para no primeiro `---` ou `##` depois da imagem, e isso importa aqui: a
resposta do ChatGPT entra sem seta nenhuma (ele numera os próprios pedidos na resposta, e
etiqueta numerada por cima disso criaria duas numerações na mesma imagem). Sem esse limite,
o script atravessaria a seção e cobraria as setas da tabela seguinte.

Rodar dentro da pasta do manual:

    python3 conferir-setas.py

Sai com código 1 quando acha divergência.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

PASTA = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
APOIO = ("fluxo-codigo.md", "MEMORIA.md", "texto-documentation.ia.md")

manual = next(p for p in sorted(PASTA.glob("*.md")) if p.name not in APOIO)
texto = manual.read_text(encoding="utf-8")
script = (PASTA / "annotate.py").read_text(encoding="utf-8")

# --- o que o annotate.py desenha ---------------------------------------------------------
desenhadas: dict[str, set[int]] = {}
for bloco in re.split(r"\n(?=annotate\()", script):
    if not bloco.startswith("annotate("):
        continue
    saida = re.search(r'saida="([^"]+)"', bloco)
    entrada = re.search(r'^annotate\(\s*\n?\s*"([^"]+)"', bloco)
    nome = saida.group(1) if saida else (entrada.group(1) if entrada else None)
    if not nome:
        continue
    # O recorte também é tupla de números, com quatro campos; marcador tem cinco.
    sem_corte = re.sub(r"corte=\(\s*\d+,\s*\d+,\s*\d+,\s*\d+\s*\)", "", bloco)
    desenhadas[nome] = {int(n) for n in
                        re.findall(r"\(\s*(\d+),\s*-?\d+,\s*-?\d+,\s*-?\d+,\s*-?\d+\s*\)",
                                   sem_corte)}

# --- o que o manual cita ------------------------------------------------------------------
citadas: dict[str, set[int]] = {}
partes = re.split(r"!\[[^\]]*\]\((imagens-tratadas/[^)]+)\)", texto)
for i in range(1, len(partes), 2):
    arquivo = Path(partes[i]).name
    antes = partes[i - 1].split("\n#")[-1]            # só o trecho depois do último título
    tabela: list[str] = []
    for linha in (partes[i + 1] if i + 1 < len(partes) else "").splitlines():
        if linha.startswith("|"):
            tabela.append(linha)
        elif tabela or linha.startswith(("---", "##")):
            break
    numeros = {int(n) for n in re.findall(r"\((\d+)\)", antes)}
    numeros |= {int(m.group(1)) for m in
                (re.match(r"\|\s*(\d+)\s*\|", l) for l in tabela) if m}
    citadas[arquivo] = numeros

# --- comparação ---------------------------------------------------------------------------
falhas = 0
for nome in sorted(set(desenhadas) | set(citadas)):
    d, c = desenhadas.get(nome, set()), citadas.get(nome, set())
    if d == c:
        print(f"ok    {nome}: {sorted(d) or 'sem seta, sem citação'}")
        continue
    falhas += 1
    print(f"ERRO  {nome}: sem citação no texto={sorted(d - c)}"
          f" | citado sem seta na imagem={sorted(c - d)}")

print(f"\nimagens: {len(desenhadas)} | setas: {sum(len(v) for v in desenhadas.values())}"
      f" | falhas: {falhas}")
sys.exit(1 if falhas else 0)

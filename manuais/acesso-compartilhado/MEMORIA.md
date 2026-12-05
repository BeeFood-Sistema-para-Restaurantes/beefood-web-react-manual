# MEMORIA.md — #135 Acesso compartilhado (dezembro/2026)

## O pedido

> *"faça um novo manual para nova funcionalidade de compartilhar contas. essa funcionalidade
> vc não consegue simular 100%, então criei um .zip anexo que te ensina e te dá todas
> instruções e imagens de como o manual deve ficar. os e-mails e imagens de e-mails deixe
> pro final do manual."*

O `.zip` virou `material-recebido/`, versionado junto: cinco documentos e doze imagens. Ele
é a fonte do manual, e é por isso que este manual tem **duas origens de imagem** — coisa que
nenhum outro da casa tinha.

## De onde vem cada imagem

| Imagem | Origem |
|---|---|
| `01-aba-acessos-compartilhados.png`, `02-convidar-pessoa.png` | **captura real** na empresa de testes, por `capturar.py capturar` |
| `03` a `07` | mockups do material (1280 px), fiéis aos componentes, com os textos copiados palavra por palavra |
| `08` a `12` | renderizações dos templates de e-mail de verdade (760 px) — o que está na imagem é o que chega na caixa |

As duas capturas reais cobrem justamente o que o material não tinha: **o caminho até a tela**
(o material nunca diz que *Acessos compartilhados* é uma **aba** de Configuração → Usuários)
e o **diálogo de convite de verdade**, com os grupos de acesso da empresa.

Toda tela do material traz no pé uma legenda citando nome de componente interno. O
`annotate.py` corta essa faixa: o leitor é o lojista.

E uma imagem do material **não** foi publicada: `tela-3-respostas-do-convite.png`, o catálogo
das cinco mensagens. O próprio material pede para citar cada frase no lugar certo do texto,
e é o que o manual faz — a tabela do Passo 2.

## O estrago do smoke teste, e a lição

O material conta o fluxo de quem já tem conta como um passo só ("confirma e está liberado"),
mas o front tem um diálogo a mais (`DialogConfirmarContaExistente`, disparado por `409`
`precisaConfirmar`). Qual dos dois é o de verdade muda o passo a passo, então foi perguntado
à API, com o raciocínio de que **um `409` não grava nada**.

A premissa estava certa; o `409` é que não existe. O que aconteceu, em ordem:

1. `POST /api/empresa2/convidado/38311/88711` com o e-mail do **próprio login da empresa de
   testes** (`contato@beefood.com.br`), escolhido justamente porque com certeza tem conta.
2. Resposta `200`, com `contaNova: true`, `convidadoID: 8`, `usuarioID: 139564` e
   `emailEnviado: true`. A lista saltou de **0 para 2** acessos, ambos com aquele e-mail.
3. O `capturar.py limpar` encerrou os dois (lista branca de e-mail + sentinela de nome).
4. **Depois disso o login do painel parou.** `validaBeeFood` responde
   `{"msg":"Usuário inativo.","resultado":false}`, e `POST /api/convidado/login` responde
   `200` com `convidado: {id: 8}` e `empresas: []` — a conta virou convidada sem empresa.

Ou seja: convidar o e-mail do próprio login, e encerrar o acesso depois, **desativou o
usuário** da empresa de testes. Não há como consertar de dentro da sessão: reativar o acesso
exige um token de lojista, que só se consegue logando. Está reportado ao dono.

**A lição, que vale para toda a casa:** o e-mail do convite nunca pode ser o login da conta
de testes, nem o de qualquer conta que alguém use para entrar. Foi anotada também na
`MEMORIA-GERAL.md`, porque derruba a captura de **todos** os manuais, não só deste.

As duas capturas deste manual foram tiradas **antes** disso, e o `conferir-setas.py` e o
`validar-imagens.py` não dependem de sessão — o manual fechou completo.

## O que ficou provado, e o que é confiança no material

| Afirmação do manual | Como está sustentada |
|---|---|
| A tela é uma aba de Configuração → Usuários, e o botão *Convidar pessoa* aparece duas vezes | captura real |
| Os quatro campos do convite, a ajuda do grupo e o aviso da empresa inteira | captura real, texto conferido no código |
| Quem já tem conta é liberado na hora, sem confirmar nada | smoke teste na API (resposta `200` com a frase do "já usa o BeeFood") |
| Os três selos, as colunas e as ações da linha | código (`regras.ts`) + material |
| As telas do lado do convidado e os cinco e-mails | material do dono |
| Prazos de 72 h e 2 h, assuntos e remetente | material do dono (`emails.md`) |

## Detalhes de anotação

As coordenadas do `annotate.py` estão em **pixel da pura**, não em fração, porque quase toda
imagem é recortada. Nas capturas reais elas saíram do `capturar.py medir`; nas imagens do
material, de uma grade de coordenadas desenhada por cima.

O raio da etiqueta sai da largura (`max(14, 0,0135 × largura)`): 29 px nas capturas de
2160, 17 nas telas de 1280 e 14 nos e-mails de 760. Sem isso, etiqueta de captura grande
sobre e-mail pequeno cobre três linhas de texto.

Nos e-mails a seta aponta sempre o **botão**, porque é o que muda de um para o outro — o
primeiro manda criar senha, os outros dois só levam ao login. O prazo do link não leva seta:
não cabe etiqueta no meio do parágrafo sem a seta atravessar texto, e o prazo está na tabela
e no texto do manual.

## O que o próximo pode aproveitar

- `capturar.py medir` (herdado do #55) continua pagando: 23 setas, nenhuma retrabalhada.
- A grade de coordenadas (`/tmp/grade.py`, 40 linhas) resolve imagem **recebida**, em que
  não há navegador para medir: desenha a régua por cima e as coordenadas saem lidas.
- Imagem recebida de terceiro quase sempre tem legenda de origem no pé. Cortar faz parte do
  tratamento, e o corte entra no `annotate.py` para ninguém esquecer.

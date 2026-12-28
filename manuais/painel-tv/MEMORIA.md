# MEMÓRIA — Manual #138: Painel de TV

## O pedido

> *"em aplicativos -> Painel de TV agora o cliente pode montar um painel com até 6 tvs da
> forma que quiser para fazer os produtos ficarem passando, pode configurar varios turnos
> com visões diferentes e depois ele abre o link na tv […] o manual não deve explorar
> todas opções e tudo que tem, a ideia é criar um SEO desse termo pra gente e tbm fazer o
> nosso mcp entender que existe essa configuração. então é um manual curto e objetivo, com
> poucas imagens e com texto das configurações existentes, sem exagero, objetivo para que
> o nosso agente de IA consiga direcionar os clientes. esse aplicativo é para qualquer
> plano ativo da beefood consegue usar. faça sem parar."*

Isso muda o formato: o manual não é inventário do editor. Ele existe para (a) ser achado
por quem busca *painel de TV* / *cardápio na TV* e (b) dar ao assistente de IA o caminho
e o vocabulário certos. Por isso **cinco imagens** e as opções em **tabela de texto**, não
em captura.

## O que o aplicativo é

Um editor de cinco etapas (*TVs*, *Conteúdo*, *Layout*, *Programação*, *Publicar*) que
monta um painel de **1 a 6 TVs**, publica, e entrega **um código de 6 caracteres e um
link por TV**. A TV abre o link no próprio navegador, sem instalar nada e sem login.

Os números que o manual afirma estão conferidos no código, um a um, no
[`fluxo-codigo.md`](fluxo-codigo.md) — inclusive os 30 segundos da publicação e o minuto
do preço e do estoque.

## As decisões

| Decisão | Por quê |
|---|---|
| Cinco imagens: Aplicativos, etapa TVs, Programação, Publicar e a TV no ar | São as únicas em que o leitor **sai fazendo algo diferente**. Conteúdo e Layout viraram tabela: o pedido foi explicitamente "poucas imagens e texto das configurações" |
| Nenhuma seta na imagem da TV | É resultado. Entra por `passthrough()` |
| Dizer "qualquer plano ativo", e **nada** sobre liberação por etapas | O cartão passou o dia preso a `allowedEmpresas: [38311]` só para o manual existir antes da liberação, e o manual chegou a trazer um aviso disso. O dono cortou em 28/12: a trava é combinação interna, o recurso é liberado para todos junto com a publicação, e ninguém de fora precisa saber. Hoje o cartão está com `exigePlanoPago: true` |
| Montar o painel de exemplo pelo modelo *Duas TVs lado a lado* | Duas telas mostram o arranjo na parede e o **link por TV** (duas linhas na etapa Publicar) sem deixar a imagem apertada |

## A captura

Painel de exemplo **Balcão do Manual** criado na sandbox (38311/39202), duas TVs
(`Z85WCR` e `XF7FF3`), publicado. O `capturar.py` tem comando para cada parte:
`estado`, `montar`, `capturar`, `publicar`, `final`, `medir` e `limpar`.

Três coisas que custaram tempo:

1. **`get_by_role("button", name="PUBLICAR")` clica na etapa errada.** O nome acessível
   casa sem olhar maiúscula, e a aba **5 Publicar** da barra de etapas vem antes na
   árvore. Clicar nela não publica nada e não dá erro nenhum: o painel ficava "ainda não
   publicado" sem explicação. O `botao_publicar()` filtra por texto em caixa alta no DOM.
2. **A situação *No ar* só existe enquanto a TV manda sinal** (corte em 120 s). A foto da
   etapa Publicar foi tirada com a aba da TV **aberta em outra página do mesmo contexto** —
   é o comando `final`, nessa ordem: publicar, abrir a TV, esperar, fotografar a etapa.
3. **O 403 do painel é o user agent, não o headless** (lição do #137). O `beefood.py` do
   `painel-entregador/` ganhou o `user_agent` de Chrome normal no `new_context`, e o login
   headless voltou a funcionar para todos os manuais que o usam.

A imagem da TV ainda deu uma volta a mais. O cardápio da sandbox tem produto clonado de
manuais antigos de importação, e a grade saía com *Combo Crispy Bbq* ao lado de *Combo
Crispy Bbq - Clone*, mesmo preço — sujeira de teste que não ilustra nada. Dois comandos
resolveram: `destaques`, que escolhe à mão os dois produtos grandes da tela *Balcão*, e
`clones`, que varre os oito setores das TVs e desmarca quem tem *Clone* no nome. O
seletor dos setores precisa casar com **os dois rótulos** — "4 produtos" enquanto tudo
está na tela e "3 de 4" depois que algum produto é escondido —, senão a lista encolhe no
meio do laço e o índice seguinte estoura. A imagem publicada é a primeira página do
ciclo, escolhida entre cinco candidatas do comando `paginas`.

## Estado

- Manual pronto: `painel-tv.md`, 5 imagens, 13 setas, três validadores limpos.
- O painel de exemplo **continua publicado** na sandbox, para refotografar sem remontar.
  `python3 capturar.py limpar` apaga quando não interessar mais.
- Não entrou, e pode virar assunto próprio: remoção de fundo das fotos por IA, o medidor
  de legibilidade (`LeituraDistancia`) e o Mural contínuo em detalhe.

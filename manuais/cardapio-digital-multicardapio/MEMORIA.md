# MEMÓRIA — Manual #139: mais de um cardápio no cardápio digital

## O pedido

> *"assim como o totem tem multicardapios agora o cardapio digital também tem, acessando
> menu cardapio digital -> cardápios, agora é possivel usar vários cardapios no mesmo
> cardapio. essa funcionalidade só funciona na noa versão do cardapio digital que fica em
> https://menu.beefood.app/{slug} a antiga é https://menu.beefood.com.br/{slug} estamos em
> fazes de testes e migrando os clientes ao poucos, semanalmente. da empresas de teste
> então é https://menu.beefood.app/beefood3"*

E, em seguida: *"faça o que o cliente ve na versao mobile + desktop na mesma tela. inclua
layout de setores e layout normal na visualização -> 2 imagens."*

As respostas do dono no formulário fecharam o recorte: escopo **médio** (as duas pontas,
com problemas comuns e FAQ curto), **três imagens** (configuração + as duas de
visualização) e aviso **só** sobre a versão nova do cardápio digital.

## O que a funcionalidade é

A aba **Cardápios** do menu *Cardápio Digital* liga outros cardápios da empresa no mesmo
link, **canal por canal** — uma chave para *Delivery* e outra para *Presencial*. O
cardápio em edição é o **Principal**, travado, e é dele a venda: o rodapé da própria aba
diz *"recebe o pedido inteiro, mesmo com itens de outros cardápios"*.

Do lado do cliente, o link de sempre passa a mostrar os dois nomes, os setores dos dois e
a barra **Todos os cardápios** com o botão **Trocar**. Cada frase que o manual cita foi
lida ao vivo em `menu.beefood.app/beefood3` e está no
[`fluxo-codigo.md`](fluxo-codigo.md), com o que a aba grava.

## As decisões

| Decisão | Por quê |
|---|---|
| Três imagens: a aba e os dois layouts do cliente | Pedido do dono. A folha *Escolha o cardápio*, o modo de um cardápio só e a página **Cardápios** viraram texto: o leitor não muda de comportamento por vê-las |
| Computador e celular **na mesma imagem**, lado a lado | Pedido do dono. O `annotate.py` ganhou o `montar()`, que recorta cada painel, cola com legenda e **desenha as setas depois** — assim o número tem o mesmo tamanho dos dois lados |
| O celular entra na escala que iguala a altura do painel do computador | Painel baixo ao lado de painel alto deixa uma faixa de fundo vazia no meio da imagem |
| Avisar só a versão nova do cardápio digital | Essa é a dependência **do cliente**. A trava interna por empresa não entra no manual (regra do dono, 28/12/2026) |
| Não repetir o cadastro de setor e produto por cardápio | Já está no manual do totem com mais de um cardápio e no de Fundamentos; aqui entra como pré-requisito e link |

## A captura

Sandbox 38311/39202 (`beefood3`), com o cardápio adicional **Sushi** (filial 50502) ligado
nos dois canais. O `capturar.py` tem `estado`, `painel`, `cliente <nome>`,
`layout <lista|setores>` e `medir <aba>`.

Quatro coisas que custaram tempo:

1. **O cardápio público guarda a configuração por cerca de um minuto.** A primeira captura
   do layout *Navegação por setores* saiu com a lista completa: a configuração tinha
   acabado de mudar. O `capturar.py` tem o `ESPERA_CACHE` por isso, e o jeito de conferir
   é olhar o título — *Categorias 19* só aparece no layout novo.
2. **O botão `Trocar` não se acha por texto.** `get_by_text("Trocar", exact=True)` devolve
   zero porque o rótulo está dentro de um botão com ícone; o que funciona é
   `get_by_role("button", name="Trocar")` — e, no computador, com `force=True`.
3. **Duas faixas cobrem o que a imagem precisa mostrar**: o balão do WhatsApp (fixo, só sai
   por CSS) e a faixa de cupom (sai escondendo o elemento que contém *"cupons! Aproveite"*).
4. **O `config_cache` da sessão é uma string JSON** que embrulha base64 + zlib — ler o
   estado da loja por ele exige `json.loads(zlib.decompress(base64.b64decode(...)))`.

## Estado

- Manual pronto: `cardapio-digital-multicardapio.md`, 3 imagens, 12 setas, validadores
  limpos.
- **O cardápio Sushi ficou ligado** nos dois canais na sandbox, para refotografar sem
  remontar o cenário. Antes deste manual a lista estava vazia.
- O **layout do cardápio** voltou para *Lista completa*, que era o valor original.
- Não entrou, e pode virar manual próprio: a página **Cardápios** (criar cardápio, limite
  do plano, *Só integração*) e o cardápio presencial com mesa.

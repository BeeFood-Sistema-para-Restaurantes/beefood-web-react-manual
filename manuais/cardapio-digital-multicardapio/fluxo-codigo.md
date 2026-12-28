# Fluxo de código — mais de um cardápio no cardápio digital (#139)

Leitura de `beefood-web-react` em 28/12/2026 (HEAD `6802e20`). Serve para saber o que a
tela grava de verdade antes de fotografar — **não** é material de publicação.

## Onde mora

| Parte | Arquivo |
|-------|---------|
| Aba **Cardápios** | `src/components/cardapio-digital/CardapiosTab.tsx` |
| Estado e auto-save | `src/hooks/useCardapiosPorCanal.ts` |
| API | `src/services/cardapiosPorCanal.ts` |
| Entrada no menu | `src/components/AppSidebar.tsx`, `src/components/mobile/MobileSidebar.tsx`, `src/data/commandPaletteCatalog.ts` (`isNew`, depois de *Link Multilojas*) |
| Montagem da aba | `src/pages/CardapioDigital.tsx` e `src/components/mobile/cardapio-digital/MobileCardapioDigitalPage.tsx` |
| Lista de cardápios da empresa | `src/contexts/FiliaisContext.tsx` (campo `cardapioAdicional`) |
| Página **Cardápios** (criar) | `src/pages/GestaoCardapios.tsx` e `src/components/cardapio-digital/AvisoCardapiosUso.tsx` |
| Layout do cardápio | `src/components/cardapio-digital/LayoutSetorSelector.tsx` (campo `layoutSetor`) |
| Teste | `tests/cardapiosPorCanal.test.tsx` |

## O que a tela grava

Um `GET` e um `POST` no mesmo endpoint,
`/api/empresaDelivery2/cardapioDigital/cardapios`:

- **GET** `…/cardapios/{empresaID}/{filialID}/{usuarioID}` devolve `cdCardapiosJson`, a
  lista dos cardápios **adicionais** ligados, cada um com `filialID`, `delivery` e
  `presencial`.
- **POST** manda o escopo, o `usuario` e a lista inteira em `cdCardapiosJson`. A resposta
  canônica volta a ser o estado da tela.

Três detalhes que importam para a captura:

1. **Não existe botão Salvar.** `useAutoSave` com `delay: 0` dispara no clique da chave, e
   o `toast` confirma com *Cardápios salvos* (ou *Erro ao salvar cardápios*). Fotografar
   antes de o toast sumir deixa a imagem com um balão em cima da lista.
2. **A linha do principal é fictícia.** `EditorCardapios` monta `linhas` com o principal
   sempre `delivery: true, presencial: true` e `disabled` — ele não vai no `cdCardapiosJson`
   e não se desliga.
3. **Só grava o que está ligado.** `alterar()` recria a lista na ordem exibida e aplica
   `.filter(item => item.delivery || item.presencial)`: cardápio com as duas chaves
   desligadas some do JSON em vez de ir como `false/false`.

A requisição ainda confere a sessão antes de sair (`A sessão mudou. Recarregue o painel.`),
tem 20 s de tempo limite e valida a resposta item por item; `carregarCardapios` espera a
gravação em curso terminar antes de reler, para a volta à aba não mostrar o estado antigo.

## Quem aparece na lista, e quem liga

`useCardapiosPorCanal` lista **todas as filiais da empresa** menos a que está em edição.
Cada linha só fica clicável quando `daEmpresa(filial, empresaID)` **e**
`filial.cardapioAdicional === true`; sem isso a linha vai `grayscale`, com o texto
*Indisponível* e a chave travada. A própria aba só se abre quando o cardápio em edição
tem `cardapioAdicional` diferente de `false` — caso contrário a tela devolve *Selecione um
cardápio habilitado*.

A aba entra pelo submenu **Cardápio Digital**, com a permissão `cardapios` do grupo de
acesso.

## Liberação interna — não entra no manual

Durante a produção deste manual o atalho **Cardápios** esteve preso a
`EMPRESAS_MENU_CARDAPIOS = [38311]` (`src/utils/cardapiosMenuAcesso.ts`), que retira o item
do menu nas demais empresas. É combinação interna para o manual existir antes da
liberação, e o recurso é liberado para todo mundo junto com a publicação: **o manual não
cita isso**, nem manda o leitor pedir liberação ao suporte. O único aviso que o leitor
recebe é o que depende dele — estar na versão nova do cardápio digital.

## Números que o manual afirma

| Afirmação do manual | Onde se comprova |
|---------------------|------------------|
| Delivery e Presencial são independentes | `canais` em `CardapiosTab.tsx`; cada chave grava o seu campo |
| O principal é travado e sempre ativo | `fixa = filial.filialID === principal.filialID` → `disabled` |
| *"O principal recebe o pedido inteiro"* | frase literal do rodapé da aba (`CardapiosTab.tsx`) |
| A prévia mostra até 3 logotipos e `+N` | `visiveis = ativos.slice(0, 3)` |
| O cliente vê em até 1 minuto | cache do cardápio público, medido no sandbox em 28/12/2026 (a chave ligada só apareceu na terceira leitura, ~70 s depois) |
| Dois layouts: *Lista completa (padrão)* e *Navegação por setores* | `LayoutSetorSelector.tsx`, campo `layoutSetor` (`false` / `true`) |
| Setor sem imagem vira cartão cinza na navegação por setores | aviso do próprio `LayoutSetorSelector.tsx` |
| *Incluído no plano* / *Contratado* / *Só integração* | coluna **Cardápio digital** em `GestaoCardapios.tsx` |
| Cardápio adicional é para marca no mesmo endereço, filial é para ponto físico | `AvisoCardapiosUso.tsx` |

## O que foi conferido na tela do cliente

Tudo o que o manual diz do lado do cliente veio de leitura ao vivo em
`menu.beefood.app/beefood3` (28/12/2026), porque o cardápio público não está neste
repositório:

| Frase | Onde aparece |
|-------|--------------|
| *Todos os cardápios* / *Combine produtos das 2 marcas na mesma sacola.* | barra acima da lista, com o botão **Trocar** |
| *Escolha o cardápio* / *Você pode combinar produtos de todos os cardápios na mesma sacola* | a folha que o **Trocar** abre |
| *Ver todos os cardápios* / *Produtos dos 2 cardápios* | primeira opção da folha |
| *Cardápio principal* | legenda do cardápio dono do link |
| *Pedido pela BeeFood3 - Manual* | subtítulo do cabeçalho depois de escolher um cardápio — a prova de que a venda é do principal |
| *Cardápio selecionado* | a mesma barra, em modo de um cardápio só |
| *2 cardápios* + os dois nomes | setor que existe nos dois (no sandbox, *Sobremesas*) |

O cardápio público do sandbox tem 19 setores somando os dois cardápios, e cada setor e
cada produto mostram o nome do cardápio de origem.

## O que não entrou no manual

- A grade de permissões do submenu e o comportamento da aba no app mobile.
- A criação de cardápio em si (limite do plano, contratação) — é assunto da página
  **Cardápios**, que merece manual próprio.
- O cadastro de setor e de produto por cardápio, que já está no manual de Fundamentos.

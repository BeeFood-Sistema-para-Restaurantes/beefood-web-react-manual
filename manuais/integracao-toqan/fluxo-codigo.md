# fluxo-codigo.md — #137 integração com o Toqan

O que acontece de verdade quando o lojista conecta a BeeFood ao Toqan, lido na
tela do portal (`portal.restaurantes.toqan.com.br`), na URL de autorização que o
Toqan abre e no que o manual #136 já tinha apurado no `beefood-web-react`. Este
arquivo **não é publicado** — ele existe para o manual poder afirmar o que afirma,
e para o assistente de documentação ter o detalhe que a tela não mostra.

## Resumo em uma linha

A "conexão externa" do Toqan é **MCP**: o Toqan é o cliente, o servidor é o mesmo
`https://docs.beefood.app/mcp` do manual #136, e a autorização é o mesmo OAuth
2.0 com código e PKCE da tela **Conectar com BeeFood**.

## O caminho da autorização, como ele aparece no navegador

O clique no **+** do cartão abre uma janela nova em `beefood.app`:

```
https://beefood.app/oauth/authorize
  ?response_type=code
  &client_id=Toqan
  &client_name=Toqan
  &redirect_uri=https%3A%2F%2Fdocs.beefood.app%2Foauth%2Fmcp%2Fcallback
  &code_challenge=<S256>
  &code_challenge_method=S256
  &state=<JWT>
```

Duas coisas valem o registro:

- **Quem volta com o código é `docs.beefood.app`, não o Toqan.** O servidor MCP da
  BeeFood é o intermediário do OAuth: ele recebe o `code` em
  `/oauth/mcp/callback` e só então devolve o Toqan para
  `https://portal.restaurantes.toqan.com.br/callback/mcp`.
- **O `state` é um JWT** e carrega o resto do caminho: `redirect_uri` do portal,
  `scope: "mcp"`, `beefoodClientId: "Toqan"`, o `verifier` do PKCE do segundo
  trecho e um `exp` de cerca de **15 minutos**. É por isso que o lojista que demora
  na tela precisa recomeçar pelo **+**.

O `client_name=Toqan` é o que a tela de consentimento escreve em *"Toqan está
pedindo acesso à sua loja"*, e é o nome que aparece depois em *Aplicativos
conectados*, na aba **Avançado** da API Aberta.

## A tela de consentimento é a do #136, sem nenhuma diferença

Treze permissões (`store`, `orders`, `catalog`, `customers`, `coupons`, `reviews`,
`stock`, `drivers`, `waiters`, `webhook`, `whatsapp`, `cash-registers`, `users`),
todas chegando marcadas porque o Toqan não manda `scopes` na URL; `cash-registers`
e `users` com `somenteLeitura`; **só o usuário principal autoriza** (`gerente` na
sessão, `403` no `approve`); código de 10 minutos de uso único, acesso de 1 hora,
renovação de 30 dias. O detalhe linha por linha está em
[`../mcp/fluxo-codigo.md`](../mcp/fluxo-codigo.md) — aqui só o que muda com o Toqan.

A janela que o Toqan abre é **estreita** (cerca de 465 px de largura) e tem
rolagem própria: a tabela das treze permissões não cabe de uma vez. Por isso a
imagem do manual é `full_page`.

## As seis ferramentas, com o prefixo do Toqan

Em *Gerenciar ferramentas*, o Toqan lista as ferramentas do servidor MCP com o
nome prefixado pelo conector e todas ligadas:

| Nome no Toqan | Ferramenta do servidor | Toca na loja? |
|---|---|---|
| `Beefood_search_beefood_api` | `search_beefood_api` | não |
| `Beefood_query_docs_filesystem_beefood_api` | `query_docs_filesystem_beefood_api` | não |
| `Beefood_submit_feedback` | `submit_feedback` | não |
| `Beefood_listar_endpoints` | `listar_endpoints` | não |
| `Beefood_detalhe_endpoint` | `detalhe_endpoint` | não |
| `Beefood_execute_beefood_request` | `execute_beefood_request` | **sim** |

A ordem na tela não é a do `tools/list`; o diálogo tem *Ativar todas*, uma chave
por ferramenta, **Cancelar** e **Salvar**. Desligar a
`Beefood_execute_beefood_request` deixa a conexão ativa e inútil: o Toqan continua
lendo a documentação pública e para de ver a loja.

## Anatomia do `/connections`

Título *Conexões externas*, subtítulo *Traga as lojas e os dados dos seus sistemas
para o Toqan*, campo **Buscar conexão** e três botões: *Credenciais salvas*,
*Conectores OAuth* e *+ Adicionar servidor MCP* (para servidor MCP que não tem
cartão na lista — a BeeFood tem).

As seções, e um detalhe que confunde:

| Seção | Quando |
|---|---|
| **Conexões principais** | o *Ecossistema iFood*, que já vem conectado e não sai da tela nem com filtro |
| **Conectado** | os conectores autorizados; com filtro sem resultado, escreve *"Nada corresponde à sua busca"* |
| **Outros** | a lista de conectores disponíveis — dezesseis no dia da captura, a BeeFood por último |

Com a BeeFood **já conectada**, a terceira seção muda de nome: vira **Disponível**
e diz *"Nenhuma listagem corresponde à sua pesquisa"*. É a mesma seção; o rótulo é
que troca. O Toqan chama cada conector de *listagem do marketplace* nas mensagens
de confirmação (*"Desconectar listagem do marketplace?"*).

O filtro do topo é o que resolve o problema do manual: sem ele, o cartão da
BeeFood fica no fim de uma lista de dezesseis concorrentes, e nenhuma captura sai
limpa. Digitando `BeeFood`, sobra o cartão da BeeFood e o *Ecossistema iFood*.

## O login do portal, para quem for recapturar

O portal é só a porta: a autenticação é do **iFood Parceiros**
(`auth.restaurantes.toqan.com.br`, Auth0, que delega em
`partners-auth.ifood.com.br`, Keycloak, `client_id=toqan`). Em ordem:

1. e-mail;
2. desafio **clique e segure** (anti-robô) — **não passa em navegador headless**;
3. senha, numa tela em que o campo de usuário vem preenchido e **desabilitado**;
4. **código de 6 dígitos por e-mail**, válido 8 minutos;
5. consentimento *Autorizar acesso ao Toqan para Parceiros*.

No primeiro acesso de cada conta, ainda vêm três passos: nome + aceite dos termos,
convite para cadastrar o WhatsApp (*Adicionar depois*) e a loja do iFood
reconhecida. O convite do WhatsApp **volta em toda sessão** e é um `dialog` modal
que intercepta clique — o `capturar.py` fecha antes de qualquer coisa.

## Desconectar

Três pontinhos do cartão → **Desconectar** → confirmação *"Desconectar listagem do
marketplace?"* / *"Desconectar 'BeeFood' deste ambiente? As ferramentas da
listagem deixarão de estar disponíveis para o agente."* O cartão volta para a
lista de disponíveis e a conversa já salva **continua existindo**, com as respostas
que tinha.

Isso é o lado do Toqan. O corte definitivo é no painel BeeFood, em **Aplicativos →
API Aberta → Avançado → Aplicativos conectados → CANCELAR ACESSO**, que invalida o
token.

## A conversa de exemplo

Pergunta usada na captura:

> No BeeFood, liste os últimos 5 pedidos do meu restaurante com valor e forma de
> pagamento, e diga quanto vendi nos últimos 30 dias.

O Toqan respondeu em **13 passos** (o número aparece na própria resposta, com
*Mostrar detalhes* ao lado), montou a tabela dos cinco pedidos e fechou com o
total do período, o ticket médio e o critério: pedidos abertos, recebidos e
fechados, cancelados de fora. Ele também apontou sozinho uma divergência entre o
valor do item e o `orderAmount` do pedido — é o tipo de leitura que ele faz com a
`execute_beefood_request`, e é o motivo de o manual mandar conferir no painel antes
de decidir pelo número.

A loja da captura é a de testes *BeeFood3 - Manual* (empresa `38311`), e o dono
autorizou publicar os números dela à vista.

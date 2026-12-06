# fluxo-codigo.md — MCP (conectar a IA ao BeeFood)

O que o sistema faz de verdade quando um assistente de IA se conecta ao BeeFood,
lido no `beefood-web-react` (`origin/main`, commit `da084f0`), no bundle que está
no ar em `https://beefood.app` e no próprio servidor MCP, conversado direto por
JSON-RPC. Este arquivo **não é publicado** — ele existe para o manual poder
afirmar o que afirma, e para o assistente de documentação ter o detalhe que as
três páginas públicas não têm.

## Resumo em uma linha

O MCP é um endereço (`https://docs.beefood.app/mcp`) que o assistente adiciona
como conector; a documentação ele lê sem login, e para tocar nos dados da loja ele
manda o lojista à tela **Conectar com BeeFood**, que é OAuth 2.0 com código de
autorização e PKCE.

## As peças, e onde cada uma mora no código

| Peça | Arquivo | O que faz |
|---|---|---|
| Painel do MCP em Aplicativos | `src/components/apps/McpSheet.tsx` | título **MCP**, descrição *Conecte o seu BeeFood a sua IA favorita*, selo *MCP + Inteligência Artificial*, quatro benefícios e o botão **Copiar link para conectar** |
| O link e os guias | `src/components/apps/mcpPanelData.ts` | `MCP_URL = 'https://docs.beefood.app/mcp'` e os três links de manual (MCP, ChatGPT, Claude) |
| Campo do link e lista de guias | `src/components/apps/McpConnectionPanel.tsx` | `McpLinkField` (input somente leitura + botão *Copiar link do MCP*) e `McpGuides` (*Manuais e exemplos de conexão*) |
| Cartão na lista de aplicativos | `src/data/appCategories.ts` | categoria **API e MCP**, com os apps `api-aberta` e `mcp` |
| Tela de consentimento | `src/pages/OAuthAuthorize.tsx` | a tela **Conectar com BeeFood**, em `/oauth/authorize` |
| Ponte com a API | `supabase/functions/oauth-authorize/index.ts` | repassa `request`, `approve` e `deny` para `https://api.beefood.app`, guardando o `PANEL_INTERNAL_SECRET` |
| Onde se cancela o acesso | `src/components/apps/ApiAbertaSheet.tsx` | aba **Avançado** → *Aplicativos conectados* → **CANCELAR ACESSO** |

## O cartão MCP não aparece para todo mundo

Em `appCategories.ts`, os dois apps da categoria *API e MCP* têm
`allowedEmpresas: API_ABERTA_ALLOWED_EMPRESAS` e `liberadoComPlanoAtivo: true`.
A lista tem quatro empresas (`107`, `38311`, `5687`, `11543`) — é fase de teste.
Quem não está nela **não vê o cartão**, e por isso não tem de onde copiar o link
dentro do painel.

O link em si é público e está nas páginas de documentação, então a conexão não
depende do cartão. O que depende de liberação é o lado da API: a chamada real sai
pela API Aberta da empresa.

## A tela "Conectar com BeeFood", linha por linha

### Quem pode autorizar

```tsx
if (!getUserSession()?.gerente) {
  setErro('Somente o usuário principal da conta pode autorizar. Entre com a conta principal.');
```

A checagem acontece **antes** de a tabela de permissões aparecer, e o `approve`
responde `403` com a mesma regra. Nenhuma das três páginas públicas diz isso, e é
o motivo mais provável de um lojista travar no meio da conexão: quem opera o dia a
dia costuma entrar com usuário secundário.

### As treze permissões

`ESCOPOS`, em `OAuthAuthorize.tsx`, e confirmado no bundle de produção
(`index-CGUENRbz.js`):

| id | Rótulo na tela | O que cobre (descrição da API Aberta) | Escrita? |
|---|---|---|---|
| `store` | Loja | Horários, entrega e pagamentos | sim |
| `orders` | Pedidos | Consultar e criar pedidos | sim |
| `catalog` | Catálogo | Produtos, grupos e complementos | sim |
| `customers` | Clientes | Dados dos clientes | sim |
| `coupons` | Cupons | Cupons de desconto | sim |
| `reviews` | Avaliações | Avaliações dos clientes | sim |
| `stock` | Estoque | Insumos, categorias, itens e movimentações | sim |
| `drivers` | Entregadores | Dados dos entregadores | sim |
| `waiters` | Garçons | Dados dos garçons | sim |
| `webhook` | Webhooks | Cadastro de webhooks | sim |
| `whatsapp` | WhatsApp | Conexões, conversas e mensagens | sim |
| `cash-registers` | Caixa | Consultar caixas | **não** (`somenteLeitura`) |
| `users` | Usuários | Consultar usuários | **não** (`somenteLeitura`) |

Três consequências que o manual usa:

- **O print publicado está velho.** Ele mostra oito linhas, com *Entregadores* e
  *Estoque* marcados como *(em breve)*. Hoje são treze, e nenhuma está em breve.
  A tabela de permissões das páginas públicas também lista nove, com o nome
  *Restaurante* onde a tela escreve **Loja**.
- **Caixa e Usuários não têm caixinha de Escrita** — a coluna sai vazia, não
  desmarcada. Quem olha rápido acha que é defeito.
- O scope antigo do caixa (`cashRegisters:read`) continua valendo como
  `cash-registers:read` na leitura e no envio.

### Tudo chega marcado

```tsx
if (Array.isArray(data.scopes) && data.scopes.length > 0) setSel(aPartirDaLista(...));
else setSel(todosAtivos());
```

Quando o assistente não pede escopo nenhum na URL — é o caso do ChatGPT e do
Claude —, a tela abre com **todas as permissões marcadas**. O lojista desmarca, não
marca. E a tela não deixa autorizar com a tabela toda vazia: o `PERMITIR` fica
desabilitado com `scopes.length === 0`, e o servidor repete a regra com
*"Selecione ao menos uma permissão."*

Marcar **Escrita** marca Leitura junto; desmarcar **Leitura** desmarca Escrita.

### A lista de cardápios não troca de restaurante

As duas páginas públicas dizem: *"Se você tem mais de um restaurante, troque pela
lista logo abaixo do nome."* **Não é o que a tela faz.** A lista vem de
`getFiliaisFromConfig()`, mostra os cardápios *daquela empresa* em `div` sem
`onClick`, e o rodapé dela avisa: *"A autorização vale para a empresa desta
conta."* Para autorizar outra empresa é preciso **Trocar conta**, que limpa a
sessão e manda para `/login?returnTo=...`.

### As mensagens que a tela sabe dar

| Situação | Texto |
|---|---|
| parâmetros inválidos, link velho ou código já usado | Este pedido de autorização é inválido ou expirou. |
| usuário secundário | Somente o usuário principal da conta pode autorizar. Entre com a conta principal. |
| sessão vencida no meio do caminho | Sessão expirada. Entre novamente. |
| tabela de permissões vazia | Selecione ao menos uma permissão. |
| API fora do ar | Não foi possível falar com a API BeeFood. Tente novamente. |
| tela aberta dentro de um iframe | Por segurança, abra esta página em uma nova aba do navegador. |

A tela também escreve, em letras pequenas: *"O acesso é aos dados reais da sua loja
e pode ser revogado a qualquer momento no menu de API."* O manual traduz esse
"menu de API" no caminho de verdade.

## Os prazos, lidos na documentação de API

| Peça | Prazo | Onde |
|---|---|---|
| código de autorização (`code`) | **10 minutos**, uso único | `/docs/oauth/autorizar-conexao` |
| token de acesso | 3600 segundos (1 hora) | `/docs/oauth/trocar-codigo` |
| token de renovação | 30 dias | `/docs/oauth/trocar-codigo` |

O assistente renova sozinho enquanto o token de renovação valer; conexão parada
mais de 30 dias precisa ser autorizada de novo. O fluxo é *Authorization Code +
PKCE* (`code_challenge_method=S256`), e a documentação recomenda que a integração
leia o `authorization_endpoint` em
`GET https://api.beefood.app/.well-known/oauth-authorization-server` em vez de
fixar o endereço da tela.

Revogar access token ou refresh token invalida os dois, e a resposta é `200` sem
corpo mesmo que o token já estivesse inválido.

## O servidor MCP, conversado direto

`POST https://docs.beefood.app/mcp` responde JSON-RPC sem login (resposta em
`text/event-stream`):

```bash
curl -sS -X POST https://docs.beefood.app/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

`initialize` devolve `serverInfo: {name: "beefood-api", version: "1.1.0", title:
"BeeFood API"}` e um texto de instruções que diz, entre outras coisas, que as
chamadas reais exigem o *Connect with BeeFood*, que não existe modo anônimo nem
campo para digitar credencial, e que o token fica no servidor e nunca é mostrado.

As seis ferramentas, com o nome que aparece na lista de permissões do Claude:

| Ferramenta | Título | Precisa de login? | Parâmetros |
|---|---|---|---|
| `search_beefood_api` | Search BeeFood API docs | não | `query`, `language` |
| `query_docs_filesystem_beefood_api` | Query BeeFood API docs filesystem | não | `command` |
| `listar_endpoints` | List endpoints | não | `lang`, `grupo`, `busca` |
| `detalhe_endpoint` | Endpoint details | não | `key`, `lang` |
| `submit_feedback` | Submit documentation feedback | não | `path`, `feedback` |
| `execute_beefood_request` | Authenticate and execute BeeFood request | **sim** | `method`, `path`, `query`, `body` |

Duas coisas que só aparecem lendo a descrição das ferramentas:

- `query_docs_filesystem_beefood_api` roda comandos de leitura (`ls`, `tree`,
  `cat`, `head`, `rg`) num sistema de arquivos **virtual, em memória**, que só tem
  as páginas da documentação. Não é terminal de máquina nenhuma, e é bom saber
  disso quando o lojista vê o assistente anunciando que vai "rodar um comando".
- `execute_beefood_request` traz as próprias regras: descrever a alteração e pedir
  confirmação antes de gravar, nunca repetir uma gravação que falhou, tratar `403`
  como escopo faltando — e o limite das rotas de relatório
  (`/v1/orders/summary*`, `/v1/drivers/summary`, `/v1/waiters/summary/*`), que é de
  cerca de **uma chamada a cada 4 segundos**.

Sem OAuth, a chamada real responde:

```json
{"error":"unauthorized","error_description":"A valid OAuth access_token is required."}
```

É esse `401` que faz o assistente abrir a tela de conexão.

## Onde se cancela o acesso, no painel

`ApiAbertaSheet.tsx`, aba **Avançado**:

- título *Aplicativos conectados*, vazio diz *Nenhum aplicativo conectado*;
- cada linha mostra `clientName` (o nome que o assistente mandou — *ChatGPT*,
  *Claude*), a data em *Conectado em DD/MM/AAAA às HH:MM*, os scopes em texto
  (`orders:read`, `orders:write`…) e o selo *Sandbox* quando for o caso;
- **CANCELAR ACESSO** abre a confirmação *"Cancelar o acesso deste aplicativo?"*,
  com a descrição *"O aplicativo perde o acesso imediatamente e precisará ser
  autorizado de novo."* e o botão *CANCELAR ACESSO (ENTER)*.

A aba lista 20 por página (`itens.length >= 20` liga o *PRÓXIMA*), e o painel só
carrega a lista quando a aba é aberta.

## O que ficou sem conferir na tela

O login da conta de teste `contato@beefood.com.br` está inativo desde o manual
#135, então nada do painel foi capturado aqui — nem o painel do MCP em
Aplicativos, nem a aba *Avançado*, nem a tela de consentimento com as treze
permissões. Tudo neste arquivo saiu de código, do bundle de produção e do servidor
MCP; as imagens do manual são os prints publicados na documentação. Quando a conta
voltar, vale recapturar a tela de consentimento: é a única imagem do manual que
está publicando um estado antigo do sistema.

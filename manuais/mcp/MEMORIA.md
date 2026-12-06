# MEMÓRIA — Manual #136: MCP (conectar a IA ao BeeFood)

## O pedido

> *"agora crie um manual sobre MCP […] esse manual fica na documentação de API da
> beefood, mas precisamos de um manual interno para que o mcp de manual consiga
> responder com mais detalhes."*

Três páginas públicas como ponto de partida:

- `https://docs.beefood.app/docs/mcp`
- `https://docs.beefood.app/docs/mcp/chatgpt`
- `https://docs.beefood.app/docs/mcp/claude`

O dono aprovou o recorte: **um** manual com os dois assistentes dentro, com as
imagens vindas das páginas públicas.

## O que o manual faz que as três páginas não fazem

É a razão de existir dele, e saiu de três fontes: o código do painel, o bundle que
está no ar e o próprio servidor MCP, conversado por JSON-RPC.

| Achado | Onde foi conferido |
|---|---|
| A tela de consentimento tem **treze** permissões, não nove | `ESCOPOS` em `src/pages/OAuthAuthorize.tsx` e o bundle `index-CGUENRbz.js` |
| **Só o usuário principal autoriza** — `gerente` na sessão, `403` no `approve` | `OAuthAuthorize.tsx` |
| As permissões chegam **todas marcadas**; o lojista desmarca | `todosAtivos()`, usado quando o cliente não manda `scopes` |
| **Caixa** e **Usuários** não têm coluna de Escrita | `somenteLeitura: true` nos dois |
| A lista de cardápios **não troca de restaurante** — as páginas públicas dizem que troca | `listaCardapios`, `div` sem `onClick`, e o rodapé *"A autorização vale para a empresa desta conta"* |
| O caminho real do "menu de API": **Aplicativos → API Aberta → Avançado → Aplicativos conectados → CANCELAR ACESSO** | `src/components/apps/ApiAbertaSheet.tsx` |
| Código de autorização de **10 minutos** e uso único; acesso de 1 hora; renovação de 30 dias | `/docs/oauth/autorizar-conexao` e `/docs/oauth/trocar-codigo` |
| As seis ferramentas, com o nome que o Claude mostra, e o limite de ~1 chamada a cada 4 s nas rotas de resumo | `tools/list` no servidor MCP, e a descrição do `execute_beefood_request` |
| Sem OAuth, a chamada real responde `{"error":"unauthorized"}` | `tools/call` no servidor, sem credencial |

O detalhe técnico inteiro está no [`fluxo-codigo.md`](fluxo-codigo.md).

## As imagens

Nenhuma tela deste manual abre no Cloud Agent: duas são de assistentes de IA (com
conta de terceiro) e a terceira é a de consentimento, que só renderiza com sessão
de lojista — e o login da sandbox `contato@beefood.com.br` está **inativo** desde o
manual #135. As doze imagens são os prints que a própria BeeFood publicou nas
páginas de documentação, baixados pelo [`importar.py`](importar.py).

Três consequências disso:

1. **Os prints já vêm marcados em verde** por quem montou a página (retângulo em
   volta do alvo e, em alguns, uma seta sem número). O `annotate.py` acrescenta só
   a **etiqueta numerada**, e a seta nova corre por cima da que já existe, na mesma
   cor, para não criar dois sistemas de marcação.
2. **A tela de permissões está defasada:** o print mostra oito linhas, duas delas
   *(em breve)*. O manual avisa isso em caixa de destaque e manda o leitor para a
   tabela das treze. Quando a conta de teste voltar, é a imagem a recapturar.
3. **A resposta do ChatGPT entrou como contexto, sem etiqueta.** Ele numera os
   cinco pedidos na própria resposta, e etiqueta verde numerada por cima disso
   criaria duas numerações na mesma imagem — a regra dos manuais #111 a #116.

As doze imagens em uso, 31 setas, conferidas pelo
[`conferir-setas.py`](conferir-setas.py). Nenhum print tem nome, telefone ou
e-mail de cliente: são da conta de demonstração *BeeFood3 - Manual*.

## Decisões de recorte

- **Um manual, não dois.** A tela *Conectar com BeeFood* é a mesma nos dois
  assistentes e é onde mora o conteúdo que o suporte precisa. Em dois manuais ela
  apareceria duas vezes, e a metade das dúvidas moraria duplicada.
- **A tela de consentimento ganhou seção própria**, entre o ChatGPT e o Claude. O
  passo a passo do Claude aponta para ela em vez de repeti-la.
- **O login do BeeFood ficou de fora.** As páginas públicas publicam o print dele,
  mas é a tela de login de sempre: o leitor não sai dela fazendo nada diferente
  (regra 0). O que importa — *entre com o usuário principal* — é texto.
- **A tela de "plugin instalado" também ficou de fora**: ela mostra ícones sem
  nome, e não prova nada que a resposta com dado real não prove melhor.
- **Entrou a barra de endereço** na tela de consentimento, com seta. É a única
  defesa do lojista contra uma tela parecida pedindo a senha dele.
- **Entraram os dois prints de resposta**, um por assistente. Parecem repetição,
  mas são a prova de que os dois leem o mesmo dado e mostram formatos diferentes
  (lista no ChatGPT, tabela no Claude) — e é a imagem que o lojista compara com a
  tela dele quando desconfia que não funcionou.

## O que ficou pendente

- **Recapturar a tela de consentimento** com as treze permissões, assim que o
  login da sandbox voltar. Depois disso, trocar a imagem 05 e apagar a caixa de
  aviso sobre o print antigo.
- **Fotografar o painel do MCP em Aplicativos** (o cartão, o campo do link e o
  botão *Copiar link para conectar*) e a aba *Avançado* da API Aberta com um
  aplicativo conectado. Hoje os dois caminhos estão só em texto.
- O cartão *MCP* em Aplicativos está liberado para quatro empresas em fase de
  teste. Quando virar geral, tirar do manual a ressalva de que ele pode não
  aparecer.

## Estado

**Concluído.** 12 imagens, 31 setas, `validar-imagens.py` e `conferir-setas.py`
sem falha.

# MEMÓRIA — Manual #137: integração com o Toqan (IA do iFood)

## O pedido

> *"novo manual de integração toqan a IA do iFood […] a ideia é ensinar como
> conectar a beefood -> em /connections esconder todos concorrentes deixar somente
> a beefood. depois criar um chat de conversa sobre vendas só para exemplificar."*

E, no meio do caminho, a correção que mudou o alvo:

> *"naõ é pra conectar o ifood, é pra conectar a BeeFood (test)"*

O login do iFood Parceiros é só a porta do portal. O que o manual ensina é a
conexão da **BeeFood** dentro do Toqan.

Três decisões vieram do dono:

| Pergunta | Resposta |
|---|---|
| Aceitar os termos do Toqan em nome dele, no primeiro acesso? | sim |
| Como esconder os concorrentes na captura? | *"usa o filtro no top da pagina para filtrar BeeFood. assim todos somem"* — o campo **Buscar conexão**, não montagem de imagem |
| Pode publicar os números da loja? | sim, loja real com os números à vista |

O filtro resolveu melhor do que o recorte: além de limpar a imagem, ele virou o
**passo 1 do manual** — é como o lojista acha o cartão numa lista de dezesseis
conectores.

## O que este manual é, no fundo

É o manual #136 (MCP) visto pelo lado de um cliente só. A "conexão externa" do
Toqan é MCP: mesmo servidor (`https://docs.beefood.app/mcp`), mesma tela
**Conectar com BeeFood**, mesmas treze permissões, mesmos prazos. O que muda é o
caminho dentro do portal do Toqan e duas coisas que não existem nos outros
assistentes:

- **Gerenciar ferramentas**, com as seis ferramentas prefixadas `Beefood_` e todas
  ligadas — e a armadilha de desligar a `Beefood_execute_beefood_request`, que
  deixa a conexão ativa e cega.
- **O Toqan já tem os dados do iFood.** Se a pergunta não citar a BeeFood, ele
  responde pelo lado do iFood e o lojista acha que a conexão não funcionou. É o
  destaque mais importante do manual.

O detalhe técnico — a URL de autorização, o `state` em JWT, o
`docs.beefood.app/oauth/mcp/callback` como intermediário, a anatomia do
`/connections` e o login do iFood — está no [`fluxo-codigo.md`](fluxo-codigo.md).

## As imagens

Seis, dezesseis setas. O caminho inteiro foi percorrido de verdade na conta do dono:
conectar, conferir, desconectar e conectar outra vez (duas vezes, para refotografar
a autorização).

Quatro coisas aprendidas na captura:

1. **O portal não abre em navegador headless.** O desafio *clique e segure* do
   login do iFood não passa. Tudo foi capturado com `headless=False` no
   `DISPLAY=:1`, com `--disable-blink-features=AutomationControlled`.
2. **O login manda código de 6 dígitos por e-mail.** O `toqan.py` para, avisa
   `PEDI O CODIGO` e fica lendo `/tmp/toqan-codigo.txt`; o código veio do Gmail
   conectado do dono. A sessão fica em `/tmp/toqan-storage.json` e **nada** da
   conta de produção do Toqan está versionado: usuário em `TOQAN_USUARIO`, senha em
   `TOQAN_SENHA`. O login é o **e-mail pessoal do dono**, e o repositório é público.
3. **O convite do WhatsApp volta em toda sessão** e é um `dialog` modal que
   intercepta clique. O `abrir()` fecha antes de qualquer captura.
4. **A janela da autorização é estreita** (≈465 px) e tem rolagem própria: só
   `full_page` pega as treze permissões e o PERMITIR na mesma imagem. Na primeira
   tentativa saíram seis linhas e o manual teria publicado meia tabela.

Nenhuma imagem tem nome, telefone ou e-mail de cliente. A loja é a de testes
*BeeFood3 - Manual*, e os números de venda estão à vista por autorização do dono.

## Decisões de recorte

- **A tela de login do BeeFood ficou de fora** (regra 0, e é o mesmo critério do
  #136): o leitor não sai dela fazendo nada diferente. Virou uma frase.
- **A confirmação de desconectar ficou de fora.** É um diálogo de sim/não que não
  mostra nada novo; o texto dele está citado no manual.
- **A lista sem filtro ficou de fora.** Ela só mostra dezesseis concorrentes, e o
  manual não ganha nada com isso — a imagem que vale é a filtrada, que é também o
  passo a seguir.
- **A conversa entrou em duas imagens.** A resposta é longa e a informação que o
  lojista procura está nas duas pontas: a tabela dos pedidos no começo, o total do
  período no fim. Em uma imagem só, uma das duas sairia cortada.
- **As treze permissões foram repetidas aqui**, em vez de mandar o leitor para o
  manual de MCP: quem conecta pelo Toqan não tem motivo para abrir outra página no
  meio da autorização.

## O que ficou pendente

- **Fotografar a aba *Avançado* da API Aberta** com o Toqan em *Aplicativos
  conectados*. O caminho do cancelamento definitivo está só em texto — é a mesma
  pendência do #136.
- O manual não mostra o Toqan **comparando** BeeFood e iFood na mesma resposta, que
  é o que a conexão tem de mais vendável. A pergunta está na lista de exemplos.

## Estado

**Concluído.** 6 imagens, 16 setas, `validar-imagens.py` e `conferir-setas.py` sem
falha. A conexão ficou **ativa** na conta do dono, com a conversa de exemplo salva.

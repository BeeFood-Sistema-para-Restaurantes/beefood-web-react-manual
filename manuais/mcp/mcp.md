# MCP — conectar o BeeFood ao ChatGPT ou ao Claude

O MCP liga o seu BeeFood a um assistente de inteligência artificial. Depois de
conectado, você pergunta em português — *"quanto vendi hoje?"*, *"quais pedidos
estão em aberto?"* — e o assistente consulta os **dados reais** do seu
restaurante para responder.

MCP é o nome do padrão que os assistentes usam para falar com sistemas de fora
(*Model Context Protocol*). Na prática, você não precisa saber nada disso: é um
endereço que se cola no assistente, uma vez.

Você conecta uma vez, em cerca de **3 minutos**, e escolhe na hora o que o
assistente pode ver e o que ele pode alterar. A sua senha é digitada no site da
BeeFood e **nunca** é entregue ao assistente.

> As imagens têm **marcações em verde** (setas e números) indicando onde clicar.

---

## Antes de começar

| Você precisa de | Detalhe |
|---|---|
| Uma conta no ChatGPT **ou** no Claude | O plano gratuito funciona nos dois. No Claude, o plano gratuito permite **um** conector personalizado. |
| O login e a senha do **usuário principal** do painel | Só o usuário principal autoriza a conexão. Usuário secundário recebe *"Somente o usuário principal da conta pode autorizar"* e não consegue concluir. |
| O endereço do servidor MCP | `https://docs.beefood.app/mcp` |

Os três valores que você vai colar no assistente:

| Campo | Valor |
|---|---|
| Nome | `BeeFood` |
| URL do servidor | `https://docs.beefood.app/mcp` |
| Autenticação | OAuth |

No painel, esse endereço fica em **Aplicativos → MCP**, no botão **Copiar link
para conectar**. O cartão está sendo liberado por etapas, empresa por empresa — se
ele ainda não aparecer no seu painel, use o endereço desta página, que é o mesmo.

---

## Conectar no ChatGPT

### 1. Abra a página de Plugins

No menu lateral do ChatGPT, clique em **Plugins** (1).

![O item Plugins no menu lateral do ChatGPT](imagens-tratadas/01-chatgpt-menu-plugins.png)

### 2. Escolha o servidor MCP personalizado

No canto superior direito, clique em **Adicionar** e escolha **Adicionar servidor
MCP personalizado** (1).

![O menu Adicionar aberto, com a opção de servidor MCP personalizado](imagens-tratadas/02-chatgpt-adicionar-servidor-mcp.png)

### 3. Preencha o formulário

![O formulário do servidor MCP preenchido](imagens-tratadas/03-chatgpt-formulario.png)

| Nº | O que fazer |
|----|-------------|
| 1 | **Nome**: digite `BeeFood`. **Descrição** é opcional, pode ficar em branco. |
| 2 | **Conexão**: mantenha *URL do servidor* selecionado e cole `https://docs.beefood.app/mcp`. |
| 3 | **Autenticação**: escolha **OAuth**. |
| 4 | Leia o aviso e marque **Entendo e quero continuar**. |
| 5 | **Criar como plugin**. |

Não mexa em *Configurações avançadas de OAuth*: o ChatGPT descobre sozinho os
endereços de autorização do BeeFood.

### 4. Continue para a BeeFood

O ChatGPT mostra a tela *Conectar a BeeFood*, com os avisos dele sobre conectores.
Clique em **Continuar em BeeFood** (1).

![A tela Conectar a BeeFood, do ChatGPT](imagens-tratadas/04-chatgpt-continuar-em-beefood.png)

Em seguida você cai no site da BeeFood e entra com o login do painel. Se já
estiver logado nesse navegador, a tela de login não aparece e você vai direto para
a autorização.

---

## A tela "Conectar com BeeFood"

É a mesma tela nos dois assistentes, e é onde você decide tudo. O que muda é só o
nome que aparece pedindo acesso.

> O print abaixo foi feito quando a tela tinha **oito** permissões, duas delas
> *(em breve)*. Hoje são **treze**, e nenhuma está em breve — a lista de verdade é
> a da tabela mais abaixo.

![A tela Conectar com BeeFood, com a tabela de permissões](imagens-tratadas/05-conectar-com-beefood.png)

| Nº | O que conferir ou fazer |
|----|-------------------------|
| 1 | O endereço tem de começar com **beefood.app**. Só digite a sua senha se ele estiver aí. |
| 2 | **Autorizando como**: o restaurante que vai liberar o acesso. A autorização vale para a empresa dessa conta, com todos os cardápios dela. |
| 3 | **Trocar conta**: para autorizar outro restaurante, é por aqui — entrando com o login dele. A lista de cardápios abaixo do nome é só informação, ela não troca de restaurante. |
| 4 | Quem está pedindo acesso: **ChatGPT**, **Claude** ou o nome da ferramenta que você está conectando. Se o nome não for o que você espera, clique em RECUSAR. |
| 5 | Colunas **Leitura** e **Escrita**, uma caixinha por permissão. Elas já chegam **todas marcadas**: desmarque o que não quiser liberar. |
| 6 | **PERMITIR**. Ele só funciona com pelo menos uma caixinha marcada. |

**Leitura** deixa o assistente consultar; **Escrita** deixa ele alterar. Marcar
Escrita marca Leitura junto, e desmarcar Leitura desmarca Escrita — não existe
alterar sem poder consultar. Se estiver em dúvida, deixe só a coluna Leitura e
libere a Escrita depois.

### As treze permissões

| Permissão | O que o assistente vê ou altera |
|---|---|
| Loja | Horários, entrega e formas de pagamento |
| Pedidos | Pedidos e o status deles |
| Catálogo | Cardápio: grupos, produtos e complementos |
| Clientes | Cadastro de clientes |
| Cupons | Cupons de desconto |
| Avaliações | Avaliações dos clientes |
| Estoque | Insumos, categorias, itens e movimentações |
| Entregadores | Dados dos entregadores |
| Garçons | Dados dos garçons |
| Webhooks | Cadastro de webhooks |
| WhatsApp | Conexões, conversas e mensagens |
| Caixa | Consulta dos caixas — **só leitura** |
| Usuários | Consulta dos usuários — **só leitura** |

**Caixa** e **Usuários** não têm caixinha na coluna Escrita: a coluna fica vazia
mesmo, não é defeito da tela. Nenhum assistente altera caixa nem usuário por aqui.

---

## A primeira pergunta no ChatGPT

Depois do **PERMITIR**, você volta para a página de Plugins com o BeeFood em
*Instalados*. Abra um **Novo chat** e pergunte, por exemplo:

> Liste os últimos 5 pedidos realizados em meu restaurante

A resposta sai com os pedidos de verdade do seu restaurante. Repare na primeira
linha, *"Consultei a API da BeeFood"*: é assim que você sabe que ele foi buscar o
dado, em vez de responder de cabeça.

![A resposta do ChatGPT com os últimos pedidos do restaurante](imagens-tratadas/06-chatgpt-resposta.png)

---

## Conectar no Claude

### 1. Abra os conectores

No menu lateral, **Personalização** (1), depois a aba **Conectores** (2). No canto
superior direito, **Adicionar** e **Adicionar conector personalizado** (3).

![Personalização, aba Conectores, com o menu Adicionar aberto](imagens-tratadas/07-claude-conectores.png)

### 2. Informe o nome e o endereço

![O diálogo de conector personalizado com nome e URL preenchidos](imagens-tratadas/08-claude-nome-e-url.png)

| Nº | O que fazer |
|----|-------------|
| 1 | No primeiro campo, digite `BeeFood`. |
| 2 | No segundo, cole `https://docs.beefood.app/mcp`. |
| 3 | **Continuar**. |

### 3. Escolha a autenticação

![As opções de autenticação e de cliente OAuth](imagens-tratadas/09-claude-autenticacao.png)

| Nº | O que fazer |
|----|-------------|
| 1 | Em **Autenticação**, marque **Entrar agora**. |
| 2 | **Não** marque *Sem login*, mesmo com a etiqueta *Detectado* do lado. Sem login, o Claude lê a documentação da BeeFood mas não chega aos dados do seu restaurante. |
| 3 | Em **Cliente OAuth**, mantenha **Usar a identidade publicada do Claude**. |
| 4 | **Adicionar**. |

### 4. Vincule a sua conta

O Claude abre o site da BeeFood numa janela nova. Se ela não abrir, ou se você a
fechou antes de terminar, a página do conector mostra *"Você começou a se conectar
a BeeFood, mas não concluiu"* — clique em **Vincular** (1) para retomar.

![A página do conector pedindo para vincular a conta](imagens-tratadas/10-claude-vincular.png)

Você entra com o login do painel e cai na tela **Conectar com BeeFood**, a mesma
da seção acima: confira o restaurante, ajuste as permissões e clique em PERMITIR.

### 5. Ajuste as permissões das ferramentas

Isso só existe no Claude. De volta na página do conector, ele lista as ferramentas
da BeeFood em dois grupos e pergunta quando pode usar cada um.

![As permissões de ferramentas do conector BeeFood no Claude](imagens-tratadas/11-claude-permissoes-ferramentas.png)

| Nº | O que é |
|----|---------|
| 1 | **Desvincular** — é por aqui que se encerra a conexão pelo lado do Claude. A seção *Como cancelar o acesso* volta nisso. |
| 2 | **Ferramentas somente leitura**: consultam a documentação da BeeFood. Já vêm como *Sempre permitir*. |
| 3 | **Ferramentas de gravação/exclusão**: são as que falam com o seu restaurante. Vêm como *Requer aprovação*. Mude para *Sempre permitir* se não quiser autorizar a cada pergunta. |
| 4 | **Authenticate and execute BeeFood request** é a mesma ferramenta para consultar e para alterar. Em *Sempre permitir*, o Claude também para de pedir confirmação antes de mudar alguma coisa — como o status de um pedido. Para confirmar caso a caso, deixe em *Requer aprovação*. |

Depois, clique em **Novo**, no menu lateral, para abrir uma conversa.

### 6. A primeira pergunta

![A resposta do Claude com os últimos pedidos do restaurante](imagens-tratadas/12-claude-resposta.png)

| Nº | O que é |
|----|---------|
| 1 | A pergunta: *"Liste os últimos 5 pedidos realizados em meu restaurante"*. |
| 2 | *"Usou a integração BeeFood, ferramentas carregadas"* — clicando aí, o Claude mostra quais consultas ele fez. |

---

## As seis ferramentas que o assistente ganha

A conexão entrega seis ferramentas ao assistente. Os nomes aparecem em inglês — é
assim que eles chegam —, e o Claude ainda os mostra em lista, como na imagem do
passo 5. Só a última toca nos dados do seu restaurante; as outras cinco leem a
documentação pública da API.

| Nome na lista | O que faz |
|---|---|
| Search BeeFood API docs | Procura um assunto na documentação da API |
| Query BeeFood API docs filesystem | Lê uma página inteira da documentação |
| List endpoints | Lista as rotas documentadas da API |
| Endpoint details | Detalha uma rota: parâmetros, resposta e erros |
| Submit documentation feedback | Avisa a BeeFood de um erro na documentação |
| Authenticate and execute BeeFood request | **Consulta e altera os dados do seu restaurante** — é a única que usa a sua autorização |

As cinco primeiras funcionam mesmo sem conexão autorizada: qualquer assistente lê
a documentação da BeeFood sem login. O que exige a tela *Conectar com BeeFood* é a
última.

## Perguntas que funcionam

- Quanto vendi hoje?
- Quais pedidos ainda estão em aberto?
- Liste os produtos do meu cardápio.
- Liste os cupons ativos.
- Mostre as últimas avaliações dos clientes.
- Qual produto mais vendeu na semana?

Duas dicas que mudam o resultado:

- **Cite a BeeFood ou o seu restaurante na pergunta.** Sem isso, o assistente às
  vezes responde de cabeça, sem consultar nada: *"No meu restaurante BeeFood,
  quais pedidos estão em aberto?"*.
- **Peça uma coisa por vez.** Relatório de três meses em uma pergunta só costuma
  bater no limite de velocidade da API e voltar com *Too Many Requests*. As
  consultas de resumo aceitam cerca de **uma por 4 segundos**.

## O que o MCP não faz

- **Não imprime, não abre caixa e não mexe no PDV.** Ele fala com a API do seu
  restaurante, não com o seu computador.
- **Não vê o que você não liberou.** Permissão desmarcada volta como erro de
  permissão para o assistente, e ele não tem como contornar.
- **Não altera caixa nem usuário.** Essas duas permissões são de consulta.
- **Não serve para dois restaurantes na mesma conexão.** Cada autorização vale
  para a empresa da conta que autorizou. Para outro restaurante, conecte de novo
  com o login dele.
- **Não substitui o painel.** Toda alteração feita pelo assistente é a mesma coisa
  que alguém fez pelo painel: aparece no sistema na hora e não desfaz sozinha.

## Quanto tempo a conexão dura

A conexão se renova sozinha enquanto estiver em uso. Duas situações pedem
autorizar de novo:

| Situação | Por quê |
|---|---|
| Você demorou no login e a conexão falhou | O link de autorização vale **10 minutos** e serve uma vez só. Volte ao assistente e comece a conexão outra vez. |
| O assistente ficou mais de **30 dias** sem ser usado | A renovação vence nesse prazo. O assistente vai pedir para conectar de novo. |

## Como cancelar o acesso

Pode ser pelos dois lados, e um não depende do outro.

**No painel BeeFood** — este é o corte definitivo: em **Aplicativos → API Aberta**,
abra a aba **Avançado**. Em *Aplicativos conectados* aparece cada assistente
conectado, com a data e as permissões que recebeu. Clique em **CANCELAR ACESSO** e
confirme. O aplicativo perde o acesso na hora e precisa ser autorizado de novo.

**No assistente**:

- ChatGPT: em **Plugins**, abra o BeeFood em *Instalados* e desconecte ou remova o
  plugin.
- Claude: em **Personalização → Conectores**, abra o BeeFood e clique em
  **Desvincular** (a seta 1 da imagem das permissões de ferramentas).

## Quando algo dá errado

| O que acontece | O que fazer |
|---|---|
| *"Somente o usuário principal da conta pode autorizar"* | Você entrou com usuário secundário. Clique em **Trocar conta** e entre com o usuário principal do restaurante. |
| *"Este pedido de autorização é inválido ou expirou"* | O link passou dos 10 minutos ou já foi usado. Recomece a conexão no assistente. |
| O botão **PERMITIR** não funciona | Nenhuma permissão marcada. Marque pelo menos uma. |
| *"Já existe um aplicativo com esse nome"* (ChatGPT) | Já existe um plugin chamado BeeFood na sua conta. Use outro nome, como `BeeFood API`, ou remova o antigo em Plugins. |
| Não consigo adicionar o conector (Claude) | No plano gratuito, o Claude aceita **um** conector personalizado. Remova o que já existe em *Personalização → Conectores*. |
| O assistente diz que não tem permissão | A permissão não foi marcada. Cancele o acesso e conecte de novo, marcando o que falta — para perguntas de pedido, por exemplo, **Pedidos**. |
| O Claude lê a documentação mas não acha o seu restaurante | A autenticação ficou em *Sem login*. Remova o conector e adicione de novo com **Entrar agora**. |
| A resposta veio sem consultar o sistema | Cite a BeeFood ou o restaurante na pergunta e peça de novo. |
| *Too Many Requests* no meio da resposta | Limite de velocidade das consultas de resumo. Espere alguns segundos e peça um período menor. |
| *"Por segurança, abra esta página em uma nova aba do navegador"* | A tela de autorização abriu dentro de outra página. Copie o endereço e abra em uma aba nova. |

## Em outras ferramentas

Qualquer ferramenta que aceite servidor MCP remoto do tipo HTTP conecta no mesmo
endereço — Cursor, Windsurf, Lovable e companhia. Em arquivo de configuração:

```json
{
  "mcpServers": {
    "beefood-docs": {
      "type": "http",
      "url": "https://docs.beefood.app/mcp"
    }
  }
}
```

No Claude Code, por linha de comando:

```bash
claude mcp add --transport http beefood-docs https://docs.beefood.app/mcp
```

A documentação da API é pública nessas ferramentas também; os dados do
restaurante continuam exigindo a autorização pela tela **Conectar com BeeFood**.

---

## Precisa de ajuda?

Fale com o **suporte BeeFood** informando qual assistente você está conectando, em
qual passo parou e a mensagem exata que apareceu na tela.

---

*Última atualização: dezembro/2026 — BeeFood · MCP*

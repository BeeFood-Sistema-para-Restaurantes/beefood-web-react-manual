# Toqan — conectar o BeeFood à IA do iFood

O Toqan é o assistente de inteligência artificial que o iFood oferece aos
restaurantes parceiros. Ele já conhece os seus números do iFood; conectando o
**BeeFood**, ele passa a responder também sobre o que acontece no seu sistema —
pedidos, formas de pagamento, vendas do período, cardápio, cupons.

Depois de conectado, você pergunta em português na conversa do Toqan — *"quanto
vendi nos últimos 30 dias?"* — e ele busca o dado **real** no seu BeeFood para
responder.

A conexão leva cerca de **2 minutos**, é feita uma vez e você escolhe na hora o
que o Toqan pode ver e o que ele pode alterar. A sua senha é digitada no site da
BeeFood e **nunca** é entregue ao Toqan.

> As imagens têm **marcações em verde** (setas e números) indicando onde clicar.

---

## Antes de começar

| Você precisa de | Detalhe |
|---|---|
| Acesso ao Toqan | Pelo portal `portal.restaurantes.toqan.com.br`, entrando com a sua conta do **iFood Parceiros**. O iFood manda um código de 6 dígitos por e-mail no login. |
| O primeiro acesso do Toqan já concluído | Nome, termos de uso e a loja do iFood reconhecida. Se o Toqan ainda pedir o seu WhatsApp, pode clicar em *Adicionar depois* — isso não atrapalha a conexão. |
| O login e a senha do **usuário principal** do painel BeeFood | Só o usuário principal autoriza. Usuário secundário recebe *"Somente o usuário principal da conta pode autorizar"* e não consegue concluir. |

A autorização vale para a **empresa daquela conta BeeFood**, com todos os
cardápios dela. Para conectar outro restaurante, é preciso autorizar com o login
dele.

Você **não** precisa do botão *Adicionar servidor MCP* nem de colar endereço
nenhum: a BeeFood tem cartão próprio na lista de conexões do Toqan.

---

## 1. Abra as conexões externas e ache a BeeFood

No menu da esquerda, clique em **Conexões externas** (1). A lista traz dezenas de
conectores; para não procurar na mão, digite `BeeFood` no campo **Buscar conexão**
(2), no topo da página. Só o cartão da BeeFood fica na tela. Clique no **+** do
cartão (3).

![A página Conexões externas com o filtro BeeFood e o cartão da BeeFood](imagens-tratadas/01-conexoes-filtro-beefood.png)

O cartão fica na seção **Outros** enquanto a conexão não existe. Depois de
conectar, ele sobe para **Conectado**.

## 2. Autorize o acesso aos seus dados

O Toqan abre uma janela do site da BeeFood. Se você não estiver logado no painel
naquele navegador, entra primeiro com o seu e-mail e senha do BeeFood; em seguida
aparece a tela **Conectar com BeeFood**, que é onde você decide tudo.

![A tela Conectar com BeeFood, com a tabela de permissões](imagens-tratadas/02-conectar-com-beefood.png)

| Nº | O que conferir ou fazer |
|----|-------------------------|
| 1 | **Autorizando como**: o restaurante que vai liberar o acesso. Confira o nome antes de continuar. Para autorizar outro restaurante, use **Trocar conta**, no canto, e entre com o login dele. |
| 2 | Colunas **Leitura** e **Escrita**, uma caixinha por permissão. Elas já chegam **todas marcadas**: desmarque o que não quiser liberar. |
| 3 | **PERMITIR**. Ele só funciona com pelo menos uma caixinha marcada. |

**Leitura** deixa o Toqan consultar; **Escrita** deixa ele alterar. Marcar Escrita
marca Leitura junto, e desmarcar Leitura desmarca Escrita — não existe alterar sem
poder consultar. Se estiver em dúvida, deixe só a coluna Leitura: para perguntar
sobre vendas, pedidos e cardápio, a leitura basta.

Confira também o endereço do navegador: a tela de autorização é da **BeeFood**, e
só nela a sua senha deve ser digitada.

### As treze permissões

| Permissão | O que o Toqan vê ou altera |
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
mesmo, não é defeito da tela.

Depois do **PERMITIR**, a janela se fecha sozinha e você volta para a lista de
conexões do Toqan.

## 3. Confira a conexão e o que o Toqan recebeu

Com o filtro `BeeFood` ainda digitado, o cartão agora aparece na seção
**Conectado**, com o selo verde (1). O botão de três pontinhos do cartão abre duas
opções: **Gerenciar ferramentas** (2) e **Desconectar** (3).

![O cartão da BeeFood conectado, com o menu de três pontinhos aberto](imagens-tratadas/03-conectado-e-menu.png)

Em **Gerenciar ferramentas** está o que a BeeFood entregou ao Toqan. São seis
ferramentas, e todas chegam ligadas.

![O diálogo Gerenciar ferramentas, com as ferramentas da BeeFood](imagens-tratadas/04-gerenciar-ferramentas.png)

| Nº | O que é |
|----|---------|
| 1 | **Ativar todas** — liga e desliga a lista inteira de uma vez. |
| 2 | Uma chave por ferramenta. Desligar uma tira só aquela habilidade do Toqan; a conexão continua ativa. |
| 3 | **Salvar**. Sem isso, o que você mexeu não vale. |

Os nomes aparecem em inglês, com o prefixo `Beefood_` — é assim que eles chegam.
Cinco leem a documentação pública da API da BeeFood; só a
`Beefood_execute_beefood_request` toca nos dados do seu restaurante, e é ela que
usa a autorização do passo 2. **Se você desligar essa, o Toqan volta a não
enxergar a sua loja.**

Em caso de dúvida, não mexa: a lista funciona como vem.

## 4. A primeira conversa sobre vendas

Clique em **Nova conversa** (1), no menu da esquerda, e pergunte citando a
BeeFood. Por exemplo:

> No BeeFood, liste os últimos 5 pedidos do meu restaurante com valor e forma de
> pagamento, e diga quanto vendi nos últimos 30 dias.

O Toqan mostra quantos passos ele deu para responder (*13 passos*, no exemplo) e,
em **Mostrar detalhes**, quais consultas fez. É assim que você sabe que ele foi
buscar o dado em vez de responder de cabeça.

A pergunta (2) e a tabela de pedidos (3) que ele montou com os dados reais:

![A conversa com a pergunta e a tabela dos últimos pedidos](imagens-tratadas/05-conversa-pergunta-e-tabela.png)

Mais abaixo, na mesma resposta, vem o total do período (1) — valor, quantidade de
pedidos e ticket médio —, junto do critério que ele usou para chegar nele.

![O total vendido nos últimos 30 dias, no fim da resposta](imagens-tratadas/06-conversa-total-30-dias.png)

A conversa fica guardada em **Conversas recentes** e o Toqan sugere os próximos
recortes (*vendas por canal*, *produtos mais vendidos*), que são só um clique.

### Perguntas que funcionam

- Quanto vendi no BeeFood nos últimos 30 dias?
- Quais pedidos do BeeFood ainda estão em aberto?
- Quantos pedidos eu tive cancelados hoje, e por quê?
- Liste os produtos do meu cardápio no BeeFood.
- Liste os cupons ativos.
- Compare as vendas do BeeFood com as do iFood neste mês.

Duas dicas que mudam o resultado:

- **Cite a BeeFood na pergunta.** O Toqan já tem os dados do iFood; sem dizer de
  onde você quer o número, ele responde pelo lado do iFood.
- **Peça um período por vez.** Relatório de três meses numa pergunta só costuma
  bater no limite de velocidade da API e voltar com erro. Peça mês a mês.

As respostas são geradas por inteligência artificial e podem conter erro — o
próprio Toqan avisa isso embaixo da caixa de mensagem. Antes de decidir alguma
coisa pelo número, confira no painel.

---

## O que a conexão não faz

- **Não imprime, não abre caixa e não mexe no PDV.** O Toqan fala com a API do seu
  restaurante, não com o seu computador.
- **Não vê o que você não liberou.** Permissão desmarcada volta como erro de
  permissão, e ele não tem como contornar.
- **Não altera caixa nem usuário.** Essas duas permissões são de consulta.
- **Não serve para dois restaurantes na mesma conexão.** Cada autorização vale
  para a empresa da conta que autorizou.
- **Não substitui o painel.** Alteração feita pelo Toqan é igual a alteração feita
  por alguém no painel: aparece no sistema na hora e não desfaz sozinha.

## Quanto tempo a conexão dura

A conexão se renova sozinha enquanto estiver em uso. Duas situações pedem
autorizar de novo:

| Situação | Por quê |
|---|---|
| Você demorou na autorização e ela falhou | O link vale **10 minutos** e serve uma vez só. Volte ao Toqan e clique no **+** do cartão outra vez. |
| O Toqan ficou mais de **30 dias** sem consultar a BeeFood | A renovação vence nesse prazo, e ele vai pedir para conectar de novo. |

## Como desconectar

Pode ser pelos dois lados, e um não depende do outro.

**No Toqan** — no cartão da BeeFood, três pontinhos → **Desconectar** (a seta 3 da
imagem do passo 3). Ele pede confirmação — *"Desconectar 'BeeFood' deste
ambiente? As ferramentas da listagem deixarão de estar disponíveis para o
agente."* — e, confirmando, a conexão cai. As conversas antigas continuam salvas,
com as respostas que já tinham.

**No painel BeeFood** — este é o corte definitivo: em **Aplicativos → API
Aberta**, abra a aba **Avançado**. Em *Aplicativos conectados* aparece o Toqan,
com a data e as permissões que recebeu. Clique em **CANCELAR ACESSO** e confirme.
O acesso cai na hora e precisa ser autorizado de novo.

Depois de desconectar no Toqan, o cartão volta para a lista de conectores
disponíveis e pode ser conectado outra vez quando você quiser.

## Quando algo dá errado

| O que acontece | O que fazer |
|---|---|
| Não acho a BeeFood na lista | Digite `BeeFood` no campo **Buscar conexão**, no topo. Com o filtro, só ela fica na tela. |
| *"Somente o usuário principal da conta pode autorizar"* | Você entrou com usuário secundário do BeeFood. Clique em **Trocar conta** e entre com o usuário principal. |
| *"Este pedido de autorização é inválido ou expirou"* | O link passou dos 10 minutos ou já foi usado. Recomece pelo **+** do cartão. |
| O botão **PERMITIR** não funciona | Nenhuma permissão marcada. Marque pelo menos uma. |
| A janela da autorização não abriu | O navegador bloqueou a janela. Libere o bloqueio de pop-up para o portal do Toqan e clique no **+** de novo. |
| Fechei a janela antes de terminar | Nada foi autorizado. Clique no **+** do cartão e refaça. |
| O Toqan responde sobre o iFood, não sobre a BeeFood | Cite a BeeFood na pergunta: *"no BeeFood, …"*. |
| O Toqan diz que não tem permissão | A permissão não foi marcada. Desconecte, conecte de novo e marque o que falta — para pergunta de pedido, por exemplo, **Pedidos**. |
| O Toqan diz que não encontra a sua loja | A ferramenta `Beefood_execute_beefood_request` pode estar desligada em *Gerenciar ferramentas*. Ligue e clique em **Salvar**. |
| A resposta veio com erro de limite de velocidade | Pergunta grande demais de uma vez. Peça um período menor. |

## Precisa de ajuda?

Fale com o **suporte BeeFood** informando em qual passo você parou e a mensagem
exata que apareceu na tela.

---

*Última atualização: dezembro/2026 — BeeFood · Integração com o Toqan*

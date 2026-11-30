# Gaveta de dinheiro — a gaveta abre sozinha, pela impressora do caixa

Ligue a chave no cadastro da impressora do caixa e a gaveta passa a abrir sozinha na venda
em dinheiro, no fechamento do caixa e na sangria. Além disso, você ganha um botão
**ABRIR GAVETA** na tela do Caixa, para abrir quando precisar — com senha de gerente.

Nada é impresso para a gaveta abrir. É por isso que agora ela também abre no **fechamento
de caixa**, a hora em que mais se precisa dela e em que não sai cupom nenhum.

> As imagens têm **marcações em verde** (setas e números) indicando onde clicar.

---

## Como funciona

A gaveta não é ligada no computador: ela é ligada **na impressora**, por um cabo parecido
com o de telefone, numa entrada chamada **DK** na traseira dela. Quem destrava a gaveta é a
própria impressora, com um pulso elétrico pelo cabo, quando recebe a ordem do BeeFood.

![Como a gaveta abre — do BeeFood para a impressora, e da impressora para a gaveta](imagens-tratadas/01-como-funciona.png)

O caminho é de mão única. O sistema avisa **"Comando enviado para a gaveta"** e nunca
"gaveta aberta", porque ninguém lê o retorno do cabo: quem confere se destravou é você,
olhando.

---

## Antes de começar

| Verifique | Por quê |
|---|---|
| O cabo da gaveta está na porta **DK** da impressora | Não é USB e não é a porta de rede. No computador, não funciona |
| A **chave** da gaveta está destravada | Gaveta trancada não abre nem com comando |
| A impressora do caixa está cadastrada e imprimindo | Se o cupom não sai, a gaveta também não abre |
| O módulo de impressão está atualizado (**1.0.6.2** ou superior) | A atualização é automática |

Quase toda impressora térmica de cupom aceita o comando — POS 80 genérica, Epson,
Bematech, Daruma, Elgin, Sunmi. As duas exceções são as opções de modelo **Epson P2** e
**Externo**: nelas o comando não existe, e o sistema avisa na hora.

A configuração é feita no **computador**. Na versão para celular o campo não aparece.

---

## Passo 1. Abrir o cadastro da impressora do caixa

No menu, vá em **Configuração → Impressão** (1). Na lista **Impressoras Cadastradas**,
encontre a impressora do caixa e clique no **lápis** da linha dela (2).

![Configuração → Impressão, com a lista de impressoras cadastradas](imagens-tratadas/02-impressoras-cadastradas.png)

| Nº | O que fazer |
|----|-------------|
| 1 | **Impressão**, no menu de Configuração. |
| 2 | **Lápis** da linha da impressora onde o cabo da gaveta está ligado. |

---

## Passo 2. Ligar a chave e testar

No cadastro da impressora, procure o cartão **Gaveta de Dinheiro**. Ligue a chave
**"Esta impressora tem gaveta de dinheiro ligada"** (1), clique em **TESTAR GAVETA** (2) e
confira se a gaveta destravou. Depois, **SALVAR** (3).

![O cartão Gaveta de Dinheiro, no cadastro da impressora](imagens-tratadas/03-card-gaveta-dinheiro.png)

| Nº | O que fazer |
|----|-------------|
| 1 | Chave **"Esta impressora tem gaveta de dinheiro ligada"**. Marque **só** na impressora onde o cabo está de fato ligado. |
| 2 | **TESTAR GAVETA** — manda a ordem na hora, sem precisar de uma venda. Fica disponível depois que a chave é ligada. |
| 3 | **SALVAR (F2)**. Sem salvar, a chave volta como estava e a gaveta não abre no dia a dia. |

O teste pede **senha de gerente** e responde **"Comando enviado para a gaveta"**, com o
aviso *"Confira se a gaveta ligada nesta impressora destravou."*

---

## Passo 3. Dizer qual é a impressora do caixa

Quem abre a gaveta é a impressora de **caixa** do usuário que está operando — e só ela.
Ainda em **Configuração → Impressão**, no cartão **Impressora do meu usuário**, clique em
**Mostrar configurações avançadas** (1) e escolha a impressora da gaveta no campo
**Impressora Caixa** (2).

![O campo Impressora Caixa, no cartão Impressora do meu usuário](imagens-tratadas/04-impressora-caixa.png)

| Nº | O que fazer |
|----|-------------|
| 1 | Link das **configurações avançadas**. Na imagem ele já está aberto, por isso aparece como *Ocultar*. |
| 2 | **Impressora Caixa**: escolha a impressora que tem a gaveta. Deixar em *Impressora padrão* não serve — o cupom sai, mas a gaveta não abre. |

Esse campo é **deste computador**. Em cada caixa da loja, repita o Passo 3 no computador
daquele caixa.

> Se o botão **ABRIR GAVETA** não aparecer no caixa depois de configurar, saia do sistema e
> entre de novo naquele computador: ele guarda a lista de impressoras por um dia.

---

## Passo 4. Desfazer a configuração antiga da impressora

Se alguém já tinha configurado a gaveta pelo **driver da impressora no Windows** — a opção
*Cash drawer* / *Open drawer before printing* —, volte essa opção para **"No cash drawer
present"**. Ela não é mais necessária e, se ficar ligada, a gaveta abre **duas vezes**.

![A opção de gaveta no driver da impressora, no Windows](imagens-tratadas/05-driver-antigo-windows.png)

O caminho no Windows é **Dispositivos → Impressoras e scanners → sua impressora →
Gerenciar → Preferências de impressão → Avançado**, na lista **Cash drawer**.

---

## Onde a gaveta abre no dia a dia

São quatro situações. Nas três automáticas ninguém clica em nada: a gaveta abre em
silêncio, e só aparece aviso na tela **se falhar** — porque aí você vai precisar da chave.

| Quando | Onde | O que você vê |
|---|---|---|
| **Venda em dinheiro confirmada** | Tela de pagamento do pedido | Nada. A gaveta simplesmente abre |
| **Sangria ou acréscimo** | Tela do Caixa | Nada |
| **Fechamento de caixa** | Tela do Caixa | Nada |
| **Botão ABRIR GAVETA** | Tela do Caixa | Pede senha de gerente e confirma *"Comando enviado para a gaveta"* |

Três delas ficam na mesma tela: **Caixa**, abrindo o caixa do dia.

![A tela do Caixa, com o botão ABRIR GAVETA](imagens-tratadas/06-caixa-abrir-gaveta.png)

| Nº | O que é |
|----|---------|
| 1 | **SANGRIA** — retirada de dinheiro. Abre a gaveta sozinha. |
| 2 | **ACRÉSCIMO** — entrada de dinheiro. Abre a gaveta sozinha. |
| 3 | **ABRIR GAVETA** — abre quando você precisar, com senha de gerente. |
| 4 | **FECHAR CAIXA** — abre a gaveta sozinha, para você conferir o dinheiro. |

O botão **ABRIR GAVETA** só existe se a impressora de caixa daquele usuário estiver com a
gaveta ligada no cadastro. Em loja que não configurou, ele não aparece — de propósito, para
não oferecer uma função que não vai funcionar.

---

## Quando o sistema pede senha de gerente

**ABRIR GAVETA** e **TESTAR GAVETA** pedem autorização, com o título **"Abrir Gaveta de
Dinheiro"** e o pedido *"Digite a senha do gerente para abrir a gaveta"*:

- Quem **já é gerente** abre direto, sem digitar nada.
- Quem **não é** precisa da senha de um gerente. Sem ela, a gaveta não abre.

Quem autorizou fica registrado. As três situações automáticas **não** pedem senha: elas
acontecem dentro de operações que já têm as próprias permissões.

---

## Se a gaveta não abrir

Primeiro leia a mensagem que apareceu na tela:

| Mensagem | O que aconteceu | O que fazer |
|---|---|---|
| **"Comando enviado para a gaveta"** | A impressora aceitou a ordem | Se a gaveta não destravou, o problema é físico: veja a lista abaixo |
| **"Gaveta não habilitada para esta impressora"** | A chave do cadastro está desligada | Refaça o Passo 2 e salve |
| **"O modelo configurado não tem comando de abertura de gaveta"** | O modelo do cadastro é **Epson P2** ou **Externo** | Corrija o modelo no cadastro da impressora |
| **"Não foi possível enviar o comando para a impressora"** | A impressora recusou ou está inacessível | Confira se ela está ligada, com papel e imprimindo |
| Aviso de que o **servidor de impressão** não está aberto | O programa de impressão não está rodando naquele computador | Mesma conferência de quando o cupom não imprime |

Se a mensagem foi **"Comando enviado para a gaveta"** e nada aconteceu, confira nesta
ordem:

1. A **chave** da gaveta está destravada?
2. O cabo está na porta **DK** da impressora — e não em outra porta, nem no computador?
3. A **tensão** da gaveta bate com a da impressora? Gaveta de 24V em impressora de 12V não
   destrava.
4. A gaveta está ligada na impressora que você escolheu no **Passo 3**?
5. Teste pelo **TESTAR GAVETA** do cadastro: ele isola o problema do fluxo de venda.

---

## Quem abriu a gaveta

Em **Configuração → Histórico Alteração**, busque por **Gaveta**. Cada tentativa relevante
aparece com o tipo **Gaveta de Dinheiro**, o que aconteceu, quem fez e quem autorizou.

![O histórico, filtrado pelas aberturas de gaveta](imagens-tratadas/07-historico-gaveta.png)

| Nº | O que é |
|----|---------|
| 1 | Tipo **Gaveta de Dinheiro** — as linhas de abertura. As linhas de tipo *Impressora* são as mudanças no cadastro, como ligar e desligar a chave. |
| 2 | O que aconteceu. No exemplo, uma tentativa que **não abriu**, com o motivo. |
| 3 | **Escudo** da liberação de segurança: clique para ver qual gerente autorizou. |

Duas regras valem a pena saber: **toda falha fica registrada**, nas quatro situações; e a
venda em dinheiro que **deu certo** não registra, para não criar uma linha por venda. É o
que faz esse histórico responder à pergunta real — *quem abriu a gaveta fora de uma venda?*

---

## O que o sistema não faz

1. **Não confirma que a gaveta abriu.** A ordem é de mão única. Se não houver gaveta no
   cabo, nada acontece e nenhum erro aparece.
2. **Não descobre se existe gaveta ligada.** Quem informa isso é você, ligando a chave.
3. **Não avisa se a gaveta ficou aberta.**
4. **Uma gaveta por impressora de caixa.** Gaveta em impressora de cozinha, bar ou
   expedição, e mais de uma gaveta na loja, não estão cobertas nesta versão.
5. **Não abre à distância.** A gaveta abre pelo computador que tem a impressora.

---

## Precisa de ajuda?

Fale com o **suporte BeeFood** informando a marca e o modelo da impressora e da gaveta, a
mensagem que apareceu na tela e se o **TESTAR GAVETA** funciona.

---

*Última atualização: novembro/2026 — BeeFood · Gaveta de dinheiro*

# Os fluxos, passo a passo

Todos os textos entre aspas aqui são os textos reais do produto, copiados dos
componentes do front e das respostas do servidor. Pode usá-los no manual como
citação literal.

O elenco é o mesmo em todos os exemplos:

| Pessoa | E-mail | Situação |
|---|---|---|
| **Carlos Dias** | `carlos@contabilidade.com.br` | Contador. Já usa o BeeFood: é usuário da própria empresa dele. |
| **Maria Souza** | `maria@agenciasabor.com.br` | Agência de marketing. Nunca usou o BeeFood. |
| **Juliana Alves** | `juliana@franquiasabor.com.br` | Franqueadora. Teve o acesso encerrado. |

E as empresas: **Pizzaria do Centro** (quem convida), **Hamburgueria da Praça** e
**Sabor Caseiro Delivery** (outros clientes das mesmas pessoas).

---

## Fluxo 1 — Convidar quem já usa o BeeFood (o mais comum)

Imagens: `tela-1`, `tela-2`, `tela-3`, `email-2`, `tela-5`, `tela-6`.

1. O lojista da Pizzaria do Centro abre **Acessos compartilhados** e clica em
   **Convidar pessoa**.
2. Preenche **e-mail**, **nome**, **telefone (opcional)** e escolhe o **grupo de
   acesso** — o mesmo grupo que ele usaria para um funcionário. O diálogo avisa,
   em destaque:

   > **Este acesso vale para a empresa inteira.** A pessoa convidada vai ver os
   > dados de todas as filiais, inclusive as que você abrir depois. Ela também
   > pode ter acesso a outros estabelecimentos — o acesso é da pessoa, não desta
   > conta.

3. Confirma. Como `carlos@contabilidade.com.br` já é um login do BeeFood, **o
   acesso é liberado na hora** e a tela mostra:

   > Carlos Dias já usa o BeeFood com esse e-mail e já tem acesso a Pizzaria do
   > Centro.

4. Na lista, a linha do Carlos aparece com o selo **Ativo**. Passando o mouse
   nele: *"Esta pessoa já usa o BeeFood com este e-mail e entra com a senha
   dela."*
5. Carlos recebe o e-mail **"Pizzaria do Centro liberou seu acesso ao BeeFood
   🔑"**, que é um **aviso**: não há link de confirmação nem senha para criar. O
   e-mail diz, com destaque, que ele *"não precisa criar nem trocar nada: é a
   mesma senha de sempre"*.
6. Carlos entra no BeeFood **como sempre entrou**, com o mesmo e-mail e a mesma
   senha. No topo do painel passa a existir o **seletor de ambiente**; clicando
   nele, ele escolhe a Pizzaria do Centro e o painel recarrega nos dados dela.

**O ponto do manual:** nada foi pedido a ele. Não houve confirmação, não houve
senha nova, e a senha dele continua sendo a dele — ninguém, nem o lojista, vê ou
troca senha de ninguém.

## Fluxo 2 — Convidar um e-mail que nunca usou o BeeFood

Imagens: `tela-2`, `tela-3`, `email-1`, `tela-4`.

1. Mesmos passos 1 e 2 do fluxo anterior, agora com
   `maria@agenciasabor.com.br`.
2. Como esse e-mail não existe no BeeFood, o acesso **fica pendente** e a tela
   mostra:

   > Convite enviado para maria@agenciasabor.com.br. O acesso vale assim que ela
   > criar a senha.

3. Na lista, a linha da Maria aparece com o selo **Aguardando criar a senha**, e
   a coluna *Último acesso* diz **Nunca acessou**.
4. Maria recebe o e-mail de **convite**, com o botão **CRIAR MINHA SENHA**. É o
   único e-mail do fluxo com link de ação. **Vale 72 horas e serve uma vez só.**
5. O link abre a tela **"Crie sua senha"**, que explica:

   > Esta senha vale para todas as empresas que compartilharem acesso com você.
   > Mínimo de 8 caracteres, com pelo menos uma letra e um número.

6. Ao salvar, ela **já entra no painel** — não volta para o login. Na lista do
   lojista, o selo vira **Ativo**.
7. Se outra empresa convidar a Maria depois disso, cai no fluxo 1: acesso na
   hora e só o e-mail de aviso (`email-3`). Ela **não cria senha de novo**.

**Casos de borda que o manual deve cobrir:**

- **Link expirado ou já usado:** a tela troca o botão por **"Receber novo
  link"**.
- **O lojista não quer esperar:** na lista, o menu da linha tem **"Reenviar
  convite"**, que gera um link novo e invalida o anterior.
- **O e-mail não saiu** (problema de envio): o acesso foi criado do mesmo jeito,
  e a tela avisa em vermelho *"O e-mail não foi enviado. Use 'Reenviar convite'
  na lista para que a pessoa receba o link."*

## Fluxo 3 — Encerrar o acesso

Imagens: `tela-1`, `email-5`.

1. No menu da linha, o lojista escolhe **Encerrar acesso** e confirma.
2. O selo vira **Acesso revogado**. A linha **continua na lista**, porque o
   lojista pode liberar de novo depois — e, quando libera, a tela diz *"Juliana
   Alves voltou a ter acesso a Pizzaria do Centro."*
3. A pessoa recebe o e-mail **"Seu acesso em Pizzaria do Centro foi
   encerrado"**.
4. As outras empresas dela **não são afetadas**: ela continua entrando com o
   mesmo login e vendo os outros clientes no seletor. Se a Pizzaria era o único
   acesso dela, o seletor simplesmente não aparece mais.

**O ponto do manual:** encerrar acesso não apaga a pessoa nem a conta dela. É
sempre reversível, e sempre por empresa.

## Fluxo 4 — Esqueci minha senha

Imagens: `tela-7`, `email-4`.

1. Na tela de login, **"Esqueci minha senha"**. O diálogo pede só o e-mail e
   diz: *"Enviaremos um link para redefinir sua senha."*
2. A resposta na tela é **sempre a mesma**, exista o e-mail ou não — é de
   propósito, para a tela não virar um jeito de descobrir quem tem conta no
   BeeFood.
3. O e-mail **"Redefinição da sua senha de acesso 🔐"** traz um link com prazo
   curto (**2 horas**).
4. A senha definida ali vale **nos dois lugares ao mesmo tempo**: no login do
   painel da empresa da pessoa e nos acessos compartilhados que ela tem. É uma
   senha só.

**O ponto do manual:** este é o mesmo "Esqueci minha senha" de todo mundo. Quem
só é lojista usa o mesmo caminho, e o link nunca tem a palavra "convidado" no
endereço.

---

## O que cada selo da lista significa

| Selo | Quer dizer | O que o lojista pode fazer |
|---|---|---|
| **Ativo** | A pessoa consegue entrar agora | Trocar o grupo de acesso, encerrar o acesso |
| **Aguardando criar a senha** | Falta ela criar a senha pelo link do e-mail | Reenviar convite, encerrar o acesso |
| **Acesso revogado** | O acesso foi encerrado por esta empresa | Liberar de novo |

**"Ativo" não significa que a pessoa criou senha aqui.** Significa que ela
consegue entrar — e quem já usava o BeeFood com aquele e-mail entra com a senha
que sempre teve. Confundir as duas coisas foi o que fez o sistema pedir senha a
quem já tinha, e é o erro que o manual não deve repetir.

## Quem pode convidar

Dentro da empresa, convidar e encerrar acesso é coisa de **gerente** (ou do
usuário principal). Um usuário comum não vê a tela.

A pessoa convidada, quando está operando a empresa de um cliente, pode gerenciar
os acessos daquela empresa se o grupo de acesso dela permitir — quem decide é
sempre o dono da empresa, pelo grupo de acesso que escolheu no convite.

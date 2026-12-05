# Material para escrever o manual do Acesso compartilhado

Esta pasta existe para um propósito só: **um agente de IA escrever o manual do
usuário sem precisar entrar no sistema, abrir caixa de e-mail nem clicar em
link**. Tudo o que a pessoa real veria está aqui em imagem e em texto.

Se você é esse agente, leia este arquivo inteiro antes de escrever a primeira
linha do manual.

---

## 1. O que é a funcionalidade, em quatro frases

Um restaurante pode dar acesso ao seu painel BeeFood para alguém de fora — o
contador, a agência de marketing, o sócio, a franqueadora. Esse acesso é **da
pessoa, identificada pelo e-mail**, e não um usuário a mais da empresa: a mesma
pessoa pode ser convidada por vários restaurantes e entra em todos com **um
login e uma senha só**, trocando de empresa por um seletor dentro do painel.

Quem convida escolhe o **grupo de acesso** que a pessoa terá naquela empresa, e
cada empresa escolhe o seu — a mesma pessoa pode ver tudo num cliente e só o
financeiro no outro. O acesso pode ser revogado a qualquer momento, e revogar
numa empresa não afeta as outras.

## 2. A regra que mais importa no manual

> **O e-mail só pede alguma coisa quando falta criar a senha. Em todos os outros
> casos ele é um aviso, e o acesso já está valendo.**

Isso vale para três situações, e só a terceira dá trabalho a quem recebe:

| Situação de quem foi convidado | O que acontece | O e-mail que chega |
|---|---|---|
| Já usa o BeeFood com aquele e-mail (é dono ou funcionário de alguma empresa) | Acesso liberado **na hora**, com a senha que a pessoa já usa | Aviso, sem link de ação |
| Já tinha criado senha de acesso compartilhado antes | Acesso liberado **na hora** | Aviso, sem link de ação |
| E-mail que não existe no BeeFood | Fica pendente até a pessoa criar a senha | Convite, com link de **72 horas** |

**Não existe "confirmar meu acesso" por e-mail.** Se você encontrar qualquer
rascunho, print antigo ou comentário falando de confirmação de acesso por
e-mail, está desatualizado — essa etapa foi removida em 05/12/2026 porque pedia
confirmação a quem já entrava no sistema todos os dias.

## 3. Os três públicos do manual

Escreva pensando em quem lê, porque as dúvidas são diferentes:

- **O lojista / dono da empresa** — quer saber como convidar, o que a pessoa vai
  conseguir ver, como limitar e como tirar o acesso depois.
- **A pessoa convidada** (contador, agência) — quer saber como entra, por que
  não precisou criar senha, como troca de cliente e o que fazer se esquecer a
  senha.
- **O suporte** — precisa reconhecer os três selos da lista, saber o que
  "Aguardando criar a senha" significa e o que o botão "Reenviar convite" faz.

## 4. Índice das imagens

Todas em `imagens/`. As de e-mail são **renderizações dos templates de
verdade** (o mesmo `.hbs` que o servidor usa em produção) — o que está na
imagem é exatamente o que chega na caixa. As de tela são mockups fiéis aos
componentes do front, feitos com os tokens de cor reais do produto; veja
`imagens/README.md` para a diferença exata e como regerar.

### E-mails

| Imagem | Assunto que a pessoa vê | Quando sai | Template |
|---|---|---|---|
| `email-1-criar-senha.png` | *{Empresa} liberou seu acesso ao BeeFood 🔑* | E-mail que não existe no BeeFood foi convidado | `convidado_convite` |
| `email-2-aviso-conta-ligada.png` | *{Empresa} liberou seu acesso ao BeeFood 🔑* | Quem já usa o BeeFood com aquele e-mail foi convidado | `convidado_acesso_liberado` |
| `email-3-aviso-mais-uma-empresa.png` | *{Empresa} liberou seu acesso ao BeeFood 🔑* | Mais uma empresa convidou quem já tinha senha | `convidado_acesso_liberado` |
| `email-4-redefinir-senha.png` | *Redefinição da sua senha de acesso 🔐* | A pessoa pediu "Esqueci minha senha" | `convidado_recuperar_senha` |
| `email-5-acesso-encerrado.png` | *Seu acesso em {Empresa} foi encerrado* | O lojista revogou o acesso | `convidado_acesso_revogado` |

As imagens 2 e 3 são o **mesmo template** em situações diferentes: na 2 a pessoa
tem conta própria e o e-mail ganha o parágrafo "não precisa criar nem trocar
nada"; na 3 ela já era convidada e o parágrafo não aparece. Use as duas no
manual: é o par que explica melhor por que ninguém precisa criar senha duas
vezes.

### Telas

| Imagem | O que mostra | Componente real que ela imita |
|---|---|---|
| `tela-1-lista-acessos.png` | A tela **Acessos compartilhados** com os três selos possíveis | `AcessosCompartilhados.tsx` + `ListaConvidados.tsx` |
| `tela-2-convidar.png` | O diálogo **Convidar pessoa** (e-mail, nome, telefone, grupo de acesso) e o aviso de que o acesso vale para a empresa inteira | `DialogConvidar.tsx` + `GrupoAcessoSelect.tsx` |
| `tela-3-respostas-do-convite.png` | As 5 mensagens que a tela mostra depois de convidar | `regras.ts` sobre as respostas de `convidadoPOST.js` |
| `tela-4-criar-senha.png` | A tela que o link do e-mail 1 abre | `ConvidadoDefinirSenha.tsx` |
| `tela-5-seletor-de-ambiente.png` | O seletor no topo do painel, de quem atende mais de uma empresa | `ComboboxAmbiente.tsx` + `FaixaConvidado.tsx` |
| `tela-6-trocar-ambiente.png` | O modal de troca de empresa, com o grupo de acesso de cada uma | `ModalTrocarAmbiente.tsx` |
| `tela-7-esqueci-minha-senha.png` | O pedido de recuperação de senha, que é o mesmo para lojista e convidado | `DialogRecuperarSenha.tsx` |

## 5. O que NÃO afirmar no manual

Cada item aqui é um erro que o material antigo cometia, ou uma pergunta que
chegou no suporte:

- ❌ **"O convidado precisa confirmar o acesso pelo e-mail."** Não existe mais.
- ❌ **"Crie uma senha para acessar a nova empresa."** Quem já entra no BeeFood
  com aquele e-mail usa a senha que já tem. Trocar de empresa nunca pede senha
  nova.
- ❌ **"Cada empresa tem um login diferente."** É um login (o e-mail) e uma senha
  para todas. Trocar a senha em qualquer lugar troca em todos.
- ❌ **"O acesso é só da matriz / desta loja."** O acesso vale para a empresa
  inteira, todas as filiais, inclusive as abertas depois do convite.
- ❌ **"O link do convite não expira"** ou **"pode ser usado de novo".** Vale 72
  horas e serve uma vez só; depois o lojista reenvia.
- ❌ **"Revogar exclui a pessoa."** Revogar tira o acesso daquela empresa. As
  outras empresas dela continuam intactas, e o lojista pode liberar de novo.
- ❌ **Não coloque no manual dado de pessoa ou empresa de verdade.** Use as
  imagens desta pasta, ou peça novas. Todos os nomes, e-mails e empresas delas
  são fictícios de propósito, e o elenco é sempre o mesmo (`telas.md`) para o
  manual contar uma história única. Se precisar de um exemplo novo, invente
  dentro desse elenco em vez de copiar um cliente real.

## 6. Onde está cada coisa

| Arquivo | Para que serve |
|---|---|
| `fluxos.md` | Os três fluxos passo a passo, com os textos exatos que aparecem |
| `emails.md` | Os cinco e-mails: quando saem, o que dizem, o que não dizem |
| `telas.md` | As sete telas: o que tem em cada uma e o que muda no celular |
| `roteiro-de-teste.md` | Para reproduzir o fluxo no sistema de verdade, pelo painel |
| `teste-explicativo.js` | Roda o fluxo no servidor narrando cada passo (abaixo) |
| `gerar-emails.js` | Rerenderiza os HTML dos e-mails a partir dos templates reais |
| `servir.js` | Servidor local para abrir os HTML no navegador e tirar print |
| `estado-atual.js` | Mostra o estado do acesso compartilhado no banco, agora |
| `fontes/` | O HTML de origem das imagens (e-mails renderizados e mockups) |
| `imagens/` | Os PNG para colocar no manual |

### O teste explicativo

```
node docs/compartilhar-conta/manual/teste-explicativo.js
```

Ele roda o fluxo inteiro contra o banco configurado no `.env`, narrando em cada
passo **o que a pessoa vê** e **o que o banco guarda**. No fim desfaz tudo o que
escreveu e devolve os acessos que já existiam exatamente como estavam — o estado
do banco antes e depois é o mesmo. Não envia e-mail: salva em `saida/` o HTML de
cada e-mail que teria saído.

Serve como fonte para o manual (a narração é o roteiro) e como alarme: se
alguma linha aparecer como `FALHA`, o comportamento mudou e o manual precisa
mudar junto. Ele escreve no banco, então aponte o `.env` para o ambiente de
teste.

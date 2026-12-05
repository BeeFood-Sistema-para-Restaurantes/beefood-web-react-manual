# Os cinco e-mails

As imagens em `imagens/email-*.png` são renderizações dos templates de verdade
(`src/templates/*.hbs`), geradas pelo mesmo código que o servidor usa para
enviar. O que está na imagem é o que chega na caixa.

Todos saem de **`naoresponda@beefood.com.br`**, com o nome de exibição
**BeeFood**. Quem aperta "responder" cai na caixa de atendimento pelo Reply-To.

**Só o primeiro pede alguma coisa.** Os outros quatro são informação.

---

## 1. Convite para criar a senha — `email-1-criar-senha.png`

- **Assunto:** *Pizzaria do Centro liberou seu acesso ao BeeFood 🔑*
- **Quando sai:** o e-mail convidado não existe em nenhum lugar do BeeFood.
- **Tem link de ação:** sim, **CRIAR MINHA SENHA**, válido por **72 horas**, uso
  único.
- **Template:** `convidado_convite.hbs`

É o único e-mail do fluxo com uma tarefa dentro. O link leva à tela de criar
senha (`tela-4`), e a senha criada ali vale para todas as empresas que
compartilharem acesso com a pessoa.

> No manual, vale explicar por que existe token no link: o único dado que
> identifica a pessoa convidada é o e-mail. Se a tela pedisse só o e-mail para
> criar a senha, qualquer um que soubesse o endereço entraria. O link é a prova
> de que quem está criando a senha é dono daquela caixa.

## 2. Aviso para quem já usa o BeeFood — `email-2-aviso-conta-ligada.png`

- **Assunto:** *Pizzaria do Centro liberou seu acesso ao BeeFood 🔑*
- **Quando sai:** a pessoa convidada já tem login no BeeFood com aquele e-mail.
- **Tem link de ação:** não. Tem um botão **ACESSAR O PAINEL**, que é só o
  endereço de login.
- **Template:** `convidado_acesso_liberado.hbs`

O acesso já está valendo quando este e-mail chega. O parágrafo em destaque é o
que mais importa para o manual:

> Você já tem conta no BeeFood com este e-mail, então **não precisa criar nem
> trocar nada**: é a mesma senha de sempre.

E o rodapé diz: *"Se você não reconhece esta empresa, avise-nos: o acesso pode
ser retirado a qualquer momento."* — é o controle que a pessoa tem sobre um
acesso que ela não pediu.

## 3. Aviso de mais uma empresa — `email-3-aviso-mais-uma-empresa.png`

- **Assunto:** *Hamburgueria da Praça liberou seu acesso ao BeeFood 🔑*
- **Quando sai:** a pessoa já tinha senha de acesso compartilhado e mais um
  cliente liberou acesso.
- **Tem link de ação:** não.
- **Template:** `convidado_acesso_liberado.hbs` (o mesmo do e-mail 2)

É o **mesmo template** do e-mail 2, sem o parágrafo "você já tem conta" — porque
aqui a pessoa já é convidada e sabe como funciona. Vale colocar os dois no
manual lado a lado: é a prova visual de que ninguém cria senha duas vezes.

Este aviso não é firula. Sem ele, a agência convidada pelo segundo cliente não
sabe que o acesso foi liberado, e o cliente fica esperando o trabalho começar.

## 4. Redefinição de senha — `email-4-redefinir-senha.png`

- **Assunto:** *Redefinição da sua senha de acesso 🔐*
- **Quando sai:** a pessoa pediu "Esqueci minha senha".
- **Tem link de ação:** sim, válido por **2 horas**.
- **Template:** `convidado_recuperar_senha.hbs`

Atende os **dois públicos**: quem tem login de lojista e quem tem acesso
compartilhado. Por isso o link não tem "convidado" no endereço — um dono de
restaurante trocando a própria senha num link com "convidado" dentro acha que
recebeu o e-mail errado.

A senha definida pelo link vale **nas duas pontas ao mesmo tempo**.

## 5. Acesso encerrado — `email-5-acesso-encerrado.png`

- **Assunto:** *Seu acesso em Pizzaria do Centro foi encerrado*
- **Quando sai:** o lojista encerrou o acesso daquela empresa.
- **Tem link de ação:** não.
- **Template:** `convidado_acesso_revogado.hbs`

O texto cita **só o nome da empresa** que encerrou. Não diz quantas outras
empresas a pessoa atende, nem quais — isso é informação de um cliente que não
interessa a outro.

Este aviso é o que torna a revogação compreensível: sem ele, o contador
descobriria que perdeu o acesso ao tentar trabalhar, e abriria chamado no
suporte achando que é defeito.

---

## Tabela resumida, para o manual

| # | Assunto | Quando | Pede algo? | Prazo |
|---|---|---|---|---|
| 1 | {Empresa} liberou seu acesso ao BeeFood 🔑 | E-mail novo no BeeFood | Sim, criar senha | 72 h |
| 2 | {Empresa} liberou seu acesso ao BeeFood 🔑 | Já tem login no BeeFood | Não | — |
| 3 | {Empresa} liberou seu acesso ao BeeFood 🔑 | Já era convidado em outra empresa | Não | — |
| 4 | Redefinição da sua senha de acesso 🔐 | Pediu recuperação de senha | Sim, criar senha | 2 h |
| 5 | Seu acesso em {Empresa} foi encerrado | Acesso revogado | Não | — |

Os e-mails 1, 2 e 3 têm **o mesmo assunto** de propósito: do ponto de vista de
quem recebe, a notícia é a mesma ("tal empresa liberou seu acesso"); o que muda
é se falta criar senha. Se o manual precisar diferenciá-los num print, use o
corpo do e-mail, não o assunto.

## Se algum texto mudar

Rode, da raiz do projeto:

```
node docs/compartilhar-conta/manual/gerar-emails.js
```

Os HTML em `fontes/` são refeitos a partir dos templates atuais. Depois,
recapture as imagens como descrito em `imagens/README.md`.

# As sete telas

As imagens em `imagens/tela-*.png` são **mockups**, não prints do sistema
rodando: foram montadas com os tokens de cor reais do produto e com os textos
copiados palavra por palavra dos componentes. Cada HTML em `fontes/` tem, no
começo, um comentário dizendo qual componente ele imita.

Dados fictícios em todas elas — **Carlos Dias**, **Maria Souza**, **Juliana
Alves**, **Pizzaria do Centro**, **Hamburgueria da Praça**, **Sabor Caseiro
Delivery**. Mantenha esse elenco se precisar de imagens novas.

---

## 1. Acessos compartilhados — `tela-1-lista-acessos.png`

Componentes: `AcessosCompartilhados.tsx`, `ListaConvidados.tsx`, `regras.ts`.

A tela principal do lojista. Subtítulo:

> A pessoa convidada opera o painel desta empresa com o login dela e pode
> atender outras empresas com o mesmo acesso.

Colunas: **Pessoa** (nome e e-mail), **Acesso** (o selo), **Grupo de acesso**,
**Último acesso**, **Também atende** e o menu de ações.

A imagem mostra as três situações possíveis de uma vez — Ativo, Aguardando criar
a senha, Acesso revogado — de propósito: é a imagem que o suporte vai olhar.

- **"Também atende +2 empresas"** só conta as empresas; nunca mostra quais. Um
  cliente não vê a carteira de clientes do outro.
- **"Nunca acessou"** aparece para quem ainda não entrou.
- No celular, a tabela vira cartões, um por pessoa, com o selo embaixo do nome.

## 2. Convidar pessoa — `tela-2-convidar.png`

Componentes: `DialogConvidar.tsx`, `GrupoAcessoSelect.tsx`.

Quatro campos: **E-mail**, **Nome**, **Telefone (opcional)** e **Grupo de
acesso**. Abaixo do grupo, a ajuda: *"Se nenhum grupo servir, crie um em
Configuração → Usuários antes de convidar."*

O aviso em caixa destacada é o texto mais importante da tela, e deve aparecer no
manual na íntegra:

> **Este acesso vale para a empresa inteira.** A pessoa convidada vai ver os
> dados de todas as filiais, inclusive as que você abrir depois. Ela também pode
> ter acesso a outros estabelecimentos — o acesso é da pessoa, não desta conta.

Os botões mostram os atalhos (**CANCELAR (ESC)**, **CONFIRMAR (F2)**) no
computador; no celular o diálogo ocupa a tela cheia e os atalhos saem dos
rótulos.

## 3. O que a tela diz depois de convidar — `tela-3-respostas-do-convite.png`

Essa imagem não é uma tela do sistema: é o **catálogo das cinco mensagens** que
aparecem depois de confirmar um convite. Use-a como referência ao escrever, e no
manual prefira citar a frase de cada situação no lugar certo do texto.

As frases vêm do servidor, não da tela — então são exatamente estas:

1. *Carlos Dias já usa o BeeFood com esse e-mail e já tem acesso a Pizzaria do
   Centro.*
2. *Convite enviado para maria@agenciasabor.com.br. O acesso vale assim que ela
   criar a senha.*
3. *Maria Souza já tem conta e vai ver a Pizzaria do Centro na próxima vez que
   entrar.*
4. *Juliana Alves voltou a ter acesso a Pizzaria do Centro.*
5. A mesma frase do caso 2, com o alerta *"O e-mail não foi enviado. Use
   'Reenviar convite' na lista para que a pessoa receba o link."*

Só o caso 5 aparece em vermelho, porque é o único em que falta uma ação do
lojista.

## 4. Crie sua senha — `tela-4-criar-senha.png`

Componentes: `ConvidadoDefinirSenha.tsx`, `PortalConvidadoLayout.tsx`.

A única tela do fluxo que pede algo a quem foi convidado, e **só abre pelo link
do e-mail 1**. Texto de apoio:

> Esta senha vale para todas as empresas que compartilharem acesso com você.
> Mínimo de 8 caracteres, com pelo menos uma letra e um número.

Variações que o manual deve mencionar:

- **link expirado ou já usado** → o botão vira **"Receber novo link"**;
- **conta que já tem senha** → o botão vira **"Esqueci minha senha"**;
- **ao salvar**, a pessoa entra direto no painel; não volta para o login.

## 5. O seletor de ambiente — `tela-5-seletor-de-ambiente.png`

Componentes: `ComboboxAmbiente.tsx`, `FaixaConvidado.tsx`.

É como a pessoa percebe, dentro do painel, que atende mais de uma empresa. Duas
regras que o manual precisa explicar, porque geram dúvida:

1. A **faixa** no topo (*"Acesso compartilhado — você está operando Pizzaria do
   Centro."*) aparece só quando a pessoa está operando a empresa **de outra
   pessoa**. Na empresa dela mesma, não há faixa.
2. O **seletor só é clicável quando existe mais de um ambiente**. Com um só, o
   nome da empresa aparece como texto — não há para onde trocar.

Fora isso, o painel é o mesmo painel; o que muda é de qual empresa são os dados.

## 6. Trocar de ambiente — `tela-6-trocar-ambiente.png`

Componente: `ModalTrocarAmbiente.tsx`.

Lista os ambientes, com o atual em primeiro lugar, marcado e não clicável. Cada
linha traz o nome da empresa, a cidade e **o grupo de acesso daquela empresa** —
na imagem: Marketing, ADM2 e Somente relatórios, na mesma pessoa.

Esse detalhe é o coração da funcionalidade para o manual: **cada empresa decide
sozinha o que a pessoa vê**. Ser gerente num cliente não dá nenhum poder no
outro.

Ao escolher, aparece a tela "abrindo empresa" e **a página recarrega**. Se o
acesso tiver sido encerrado nesse meio-tempo, o aviso é *"Este acesso foi
encerrado."* e a lista se atualiza.

Quando há muitas empresas, aparece um campo de busca no topo da lista.

## 7. Esqueci minha senha — `tela-7-esqueci-minha-senha.png`

Componente: `DialogRecuperarSenha.tsx`.

Pede só o e-mail: *"Enviaremos um link para redefinir sua senha."* Serve aos
dois públicos — lojista e pessoa convidada.

A resposta é **sempre a mesma frase**, exista o e-mail ou não. Se o manual
mostrar a mensagem de sucesso, não prometa que "o e-mail foi enviado para a sua
conta": a frase é neutra de propósito, para a tela não virar um detector de quem
tem conta no BeeFood.

---

## Para gerar imagens novas

1. Edite ou crie o HTML em `fontes/` (eles usam o `fontes/_estilo.css`, que tem
   os tokens de cor reais do produto).
2. Suba o servidor local, porque o navegador não carrega CSS em `file://`:

   ```
   node docs/compartilhar-conta/manual/servir.js
   ```

3. Abra `http://127.0.0.1:5599/fontes/<arquivo>.html` e capture.

Detalhes de largura e enquadramento em `imagens/README.md`.

# texto-documentation.ia.md — #135 Acesso compartilhado

> **O que é este arquivo:** o **texto pronto** (prompt) para colar no construtor de documentação
> do app e gerar o manual na interface do BeeFood. Copie o bloco abaixo da linha `---` e cole.

---

## PROMPT (copiar e colar)

Crie um manual novo, **"Acesso compartilhado"**, no grupo de **Configuração** (junto de
Usuários), no slug `acesso-compartilhado`. É funcionalidade nova, liberada por etapas: não
existe página anterior para substituir.

**Leia APENAS os arquivos abaixo (não varra o resto do projeto):**

1. **Conteúdo do manual (use na íntegra):**
   `beefood-web-react-manual/manuais/acesso-compartilhado/acesso-compartilhado.md`

2. **Imagens (use estas 12, nesta ordem):**
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/01-aba-acessos-compartilhados.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/02-convidar-pessoa.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/03-lista-acessos.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/04-criar-senha.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/05-seletor-de-ambiente.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/06-trocar-ambiente.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/07-esqueci-minha-senha.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/08-email-convite-criar-senha.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/09-email-quem-ja-usa-beefood.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/10-email-mais-uma-empresa.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/11-email-redefinir-senha.png`
   - `beefood-web-react-manual/manuais/acesso-compartilhado/imagens-tratadas/12-email-acesso-encerrado.png`

**NÃO leia** outros arquivos da pasta (`fluxo-codigo.md`, `MEMORIA.md`, `annotate.py`,
`capturar.py`, `conferir-setas.py`, `imagens-puras/`, `material-recebido/`).

**Como montar a página:**

- Use o conteúdo do `acesso-compartilhado.md` exatamente como está (seções, textos e tabelas).
- Insira as 12 imagens na ordem acima, com as legendas da tabela no fim deste arquivo.
- **A seção dos cinco e-mails fica no fim da página**, com as imagens 8 a 12 — foi pedido
  assim: o leitor resolve o que precisa na tela primeiro, e consulta os e-mails depois.
- pt-BR, direto ao ponto. A página atende **três leitores**: o lojista que convida, a pessoa
  convidada (contador, agência) e o suporte, que precisa reconhecer os três selos.
- Mantenha em destaque, porque é o que evita chamado: **o e-mail só pede alguma coisa quando
  falta criar a senha**; nos outros casos é aviso, e o acesso já está valendo.
- Mantenha a caixa de aviso que explica por que a aba pode ainda não aparecer (liberação por
  etapas e grupo de acesso de gerente).
- Mantenha a seção **"O que o sistema não faz"** inteira, sem suavizar.
- Todos os nomes, e-mails e empresas das imagens são **fictícios**. Não troque por dado real
  e não cite cliente de verdade em nenhum exemplo.
- **Não** publique o `fluxo-codigo.md` nem qualquer referência interna (nome de componente,
  de rota ou de tabela).

---

## Anexo — legendas das imagens (na ordem)

| Ordem | Arquivo (em `imagens-tratadas/`) | Tipo | Legenda |
|------:|----------------------------------|------|---------|
| 1 | `01-aba-acessos-compartilhados.png` | passo | Configuração → Usuários, na aba Acessos compartilhados |
| 2 | `02-convidar-pessoa.png` | passo | O diálogo Convidar pessoa, preenchido |
| 3 | `03-lista-acessos.png` | passo | A lista de acessos compartilhados, com os três selos |
| 4 | `04-criar-senha.png` | passo | A tela Crie sua senha, aberta pelo link do convite |
| 5 | `05-seletor-de-ambiente.png` | contexto | O painel com a faixa de acesso compartilhado e o seletor de empresa |
| 6 | `06-trocar-ambiente.png` | passo | A troca de empresa, com o grupo de acesso de cada uma |
| 7 | `07-esqueci-minha-senha.png` | passo | O pedido de recuperação de senha |
| 8 | `08-email-convite-criar-senha.png` | e-mail | O e-mail de convite, com o botão CRIAR MINHA SENHA |
| 9 | `09-email-quem-ja-usa-beefood.png` | e-mail | O e-mail de aviso para quem já tem conta no BeeFood |
| 10 | `10-email-mais-uma-empresa.png` | e-mail | O e-mail de aviso de mais um cliente |
| 11 | `11-email-redefinir-senha.png` | e-mail | O e-mail de redefinição de senha |
| 12 | `12-email-acesso-encerrado.png` | e-mail | O e-mail de acesso encerrado |

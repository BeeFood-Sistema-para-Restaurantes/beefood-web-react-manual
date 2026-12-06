# texto-documentation.ia.md — #136 MCP

> **O que é este arquivo:** o **texto pronto** (prompt) para colar no construtor de documentação
> do app e gerar o manual na interface do BeeFood. Copie o bloco abaixo da linha `---` e cole.

---

## PROMPT (copiar e colar)

Crie um manual novo, **"MCP"**, no grupo de **Aplicativos** (junto de API Aberta), no slug
`mcp`. É funcionalidade nova: não existe página anterior para substituir.

**Leia APENAS os arquivos abaixo (não varra o resto do projeto):**

1. **Conteúdo do manual (use na íntegra):**
   `beefood-web-react-manual/manuais/mcp/mcp.md`

2. **Imagens (use estas 12, nesta ordem):**
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/01-chatgpt-menu-plugins.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/02-chatgpt-adicionar-servidor-mcp.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/03-chatgpt-formulario.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/04-chatgpt-continuar-em-beefood.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/05-conectar-com-beefood.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/06-chatgpt-resposta.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/07-claude-conectores.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/08-claude-nome-e-url.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/09-claude-autenticacao.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/10-claude-vincular.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/11-claude-permissoes-ferramentas.png`
   - `beefood-web-react-manual/manuais/mcp/imagens-tratadas/12-claude-resposta.png`

**NÃO leia** outros arquivos da pasta (`fluxo-codigo.md`, `MEMORIA.md`, `annotate.py`,
`importar.py`, `conferir-setas.py`, `imagens-puras/`).

**Como montar a página:**

- Use o conteúdo do `mcp.md` exatamente como está (seções, textos e tabelas).
- Insira as 12 imagens na ordem acima, com as legendas da tabela no fim deste arquivo.
- Faça a apresentação das imagens **igual ao menu "Abrir Caixa"**.
- pt-BR, didático. A página atende **dois leitores**: o lojista que vai conectar e o suporte,
  que precisa reconhecer em que passo a pessoa travou.
- A tela **Conectar com BeeFood** aparece uma única vez, entre os dois assistentes — ela é a
  mesma nos dois, e o manual do Claude aponta para ela. Não duplique.
- Mantenha os dois destaques que evitam chamado: **só o usuário principal autoriza** e **as
  permissões já chegam todas marcadas** (o lojista desmarca, não marca).
- Mantenha o aviso de que o print da tela de permissões foi feito com oito linhas e que hoje
  são treze — a lista que vale é a da tabela.
- Mantenha a tabela das **treze permissões** e a observação de que Caixa e Usuários não têm
  coluna de Escrita.
- Na tabela das **seis ferramentas**, mantenha os nomes em inglês como estão: é assim que
  eles aparecem na tela do Claude, e é por eles que o lojista procura.
- Mantenha as seções **"O que o MCP não faz"** e **"Quando algo dá errado"** inteiras, sem
  suavizar.
- Os dados das imagens são da conta de demonstração da BeeFood. Não troque por dado real e
  não cite cliente de verdade em nenhum exemplo.
- **Não** publique o `fluxo-codigo.md` nem qualquer referência interna (nome de componente,
  de rota, de scope técnico ou de tabela).

---

## Anexo — legendas das imagens (na ordem)

| Ordem | Arquivo (em `imagens-tratadas/`) | Tipo | Legenda |
|------:|----------------------------------|------|---------|
| 1 | `01-chatgpt-menu-plugins.png` | passo | O item Plugins, no menu lateral do ChatGPT |
| 2 | `02-chatgpt-adicionar-servidor-mcp.png` | passo | O menu Adicionar, com a opção de servidor MCP personalizado |
| 3 | `03-chatgpt-formulario.png` | passo | O formulário do servidor MCP preenchido |
| 4 | `04-chatgpt-continuar-em-beefood.png` | passo | A tela Conectar a BeeFood, do ChatGPT |
| 5 | `05-conectar-com-beefood.png` | passo | A tela Conectar com BeeFood, com a tabela de permissões |
| 6 | `06-chatgpt-resposta.png` | contexto | A resposta do ChatGPT com os últimos pedidos |
| 7 | `07-claude-conectores.png` | passo | Personalização → Conectores, com o menu Adicionar aberto |
| 8 | `08-claude-nome-e-url.png` | passo | O conector personalizado com nome e endereço preenchidos |
| 9 | `09-claude-autenticacao.png` | passo | As opções de autenticação e de cliente OAuth |
| 10 | `10-claude-vincular.png` | passo | A página do conector pedindo para vincular a conta |
| 11 | `11-claude-permissoes-ferramentas.png` | passo | As permissões de ferramentas do conector BeeFood |
| 12 | `12-claude-resposta.png` | passo | A resposta do Claude com os últimos pedidos |

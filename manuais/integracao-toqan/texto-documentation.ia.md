# texto-documentation.ia.md — #137 integração com o Toqan

> **O que é este arquivo:** o **texto pronto** (prompt) para colar no construtor de documentação
> do app e gerar o manual na interface do BeeFood. Copie o bloco abaixo da linha `---` e cole.

---

## PROMPT (copiar e colar)

Crie um manual novo, **"Toqan (IA do iFood)"**, no grupo de **Aplicativos** (junto de API Aberta
e MCP), no slug `toqan`. É funcionalidade nova: não existe página anterior para substituir.

**Leia APENAS os arquivos abaixo (não varra o resto do projeto):**

1. **Conteúdo do manual (use na íntegra):**
   `beefood-web-react-manual/manuais/integracao-toqan/integracao-toqan.md`

2. **Imagens (use estas 6, nesta ordem):**
   - `beefood-web-react-manual/manuais/integracao-toqan/imagens-tratadas/01-conexoes-filtro-beefood.png`
   - `beefood-web-react-manual/manuais/integracao-toqan/imagens-tratadas/02-conectar-com-beefood.png`
   - `beefood-web-react-manual/manuais/integracao-toqan/imagens-tratadas/03-conectado-e-menu.png`
   - `beefood-web-react-manual/manuais/integracao-toqan/imagens-tratadas/04-gerenciar-ferramentas.png`
   - `beefood-web-react-manual/manuais/integracao-toqan/imagens-tratadas/05-conversa-pergunta-e-tabela.png`
   - `beefood-web-react-manual/manuais/integracao-toqan/imagens-tratadas/06-conversa-total-30-dias.png`

**NÃO leia** outros arquivos da pasta (`fluxo-codigo.md`, `MEMORIA.md`, `annotate.py`,
`capturar.py`, `toqan.py`, `conferir-setas.py`, `imagens-puras/`).

**Como montar a página:**

- Use o conteúdo do `integracao-toqan.md` exatamente como está (seções, textos e tabelas).
- Insira as 6 imagens na ordem acima, com as legendas da tabela no fim deste arquivo.
- Faça a apresentação das imagens **igual ao menu "Abrir Caixa"**.
- pt-BR, didático. A página atende **dois leitores**: o lojista que vai conectar e o suporte,
  que precisa reconhecer em que passo a pessoa travou.
- Mantenha os três destaques que evitam chamado: **só o usuário principal autoriza**, **as
  permissões já chegam todas marcadas** (o lojista desmarca, não marca) e **citar a BeeFood na
  pergunta**, senão o Toqan responde pelo lado do iFood.
- Mantenha o caminho do filtro **Buscar conexão** no passo 1: é o que faz o lojista achar o
  cartão numa lista de dezenas de conectores.
- Mantenha a tabela das **treze permissões** e a observação de que Caixa e Usuários não têm
  coluna de Escrita.
- Na parte das ferramentas, mantenha os nomes em inglês com o prefixo `Beefood_` como estão: é
  assim que eles aparecem na tela do Toqan, e é por eles que o lojista procura. Mantenha o
  aviso de que desligar a `Beefood_execute_beefood_request` cega a conexão.
- Mantenha as seções **"O que a conexão não faz"**, **"Como desconectar"** (os dois lados: no
  Toqan e no painel BeeFood) e **"Quando algo dá errado"** inteiras, sem suavizar.
- Mantenha o aviso de que a resposta é gerada por IA e pode conter erro.
- As imagens são da conta de demonstração da BeeFood. Não troque os números por outros e não
  cite cliente de verdade em nenhum exemplo.
- **Não** publique o `fluxo-codigo.md` nem qualquer referência interna (endereço de OAuth, nome
  de rota, de scope técnico, de componente ou de tabela).
- Se existir link para o manual de **MCP**, aponte para ele como leitura relacionada: é a mesma
  conexão, em outros assistentes.

---

## Anexo — legendas das imagens (na ordem)

| Ordem | Arquivo (em `imagens-tratadas/`) | Tipo | Legenda |
|------:|----------------------------------|------|---------|
| 1 | `01-conexoes-filtro-beefood.png` | passo | Conexões externas, com o filtro BeeFood e o cartão da BeeFood |
| 2 | `02-conectar-com-beefood.png` | passo | A tela Conectar com BeeFood, com a tabela de permissões |
| 3 | `03-conectado-e-menu.png` | passo | O cartão da BeeFood conectado, com o menu de três pontinhos aberto |
| 4 | `04-gerenciar-ferramentas.png` | passo | O diálogo Gerenciar ferramentas, com as seis ferramentas da BeeFood |
| 5 | `05-conversa-pergunta-e-tabela.png` | passo | A conversa com a pergunta e a tabela dos últimos pedidos |
| 6 | `06-conversa-total-30-dias.png` | contexto | O total vendido nos últimos 30 dias, no fim da resposta |

# texto-documentation.ia.md — #139 Mais de um cardápio no cardápio digital

> **O que é este arquivo:** o **texto pronto** (prompt) para colar no construtor de documentação
> do app e gerar o manual na interface do BeeFood. Copie o bloco abaixo da linha `---` e cole.

---

## PROMPT (copiar e colar)

Crie um manual novo, **"Cardápio digital: mais de um cardápio no mesmo link"**, no grupo de
**Cardápio Digital**, no slug `cardapio-digital-multicardapio`. É funcionalidade nova: não
existe página anterior para substituir. Deixe-o ao lado do manual do totem com mais de um
cardápio, porque é a mesma ideia no outro canal.

**Leia APENAS os arquivos abaixo (não varra o resto do projeto):**

1. **Conteúdo do manual (use na íntegra):**
   `beefood-web-react-manual/manuais/cardapio-digital-multicardapio/cardapio-digital-multicardapio.md`

2. **Imagens (use estas 3, nesta ordem):**
   - `beefood-web-react-manual/manuais/cardapio-digital-multicardapio/imagens-tratadas/01-painel-aba-cardapios.png`
   - `beefood-web-react-manual/manuais/cardapio-digital-multicardapio/imagens-tratadas/02-cliente-lista-completa.png`
   - `beefood-web-react-manual/manuais/cardapio-digital-multicardapio/imagens-tratadas/03-cliente-navegacao-setores.png`

**NÃO leia** outros arquivos da pasta (`fluxo-codigo.md`, `MEMORIA.md`, `annotate.py`,
`capturar.py`, `conferir-setas.py`, `imagens-puras/`).

**Como montar a página:**

- Use o conteúdo do `cardapio-digital-multicardapio.md` exatamente como está (seções, textos e
  tabelas).
- Insira as 3 imagens na ordem acima, com as legendas da tabela no fim deste arquivo.
- Faça a apresentação das imagens **igual ao menu "Abrir Caixa"**.
- As duas imagens do cliente mostram **o computador e o celular na mesma imagem**. Não corte,
  não separe em duas e não troque a ordem: o leitor compara os dois lados.
- pt-BR, didático, **curto**. Não acrescente seções, não descreva tela que o manual não mostra
  e não invente nome de botão.
- A página é também a **porta de entrada de busca** para quem procura *dois cardápios no
  cardápio digital*, *multicardápio*, *duas marcas no mesmo link*, *dark kitchen*, *cardápio
  adicional*. Mantenha o título, a primeira frase e os títulos de seção com essas palavras.
- Mantenha o caminho **Cardápio Digital → Cardápios** visível logo no começo: é por ele que o
  atendimento e o assistente de IA direcionam o cliente.
- Mantenha os quatro fatos que evitam chamado: a funcionalidade **só existe na versão nova do
  cardápio digital** (`menu.beefood.app`), as chaves de **Delivery e Presencial são
  independentes**, **não há botão Salvar** e **o pedido é uma venda só, do cardápio principal**.
- Mantenha o aviso de que as lojas estão sendo **migradas aos poucos** para a versão nova e que
  quem ainda está no link antigo deve falar com o suporte. Não transforme isso em restrição de
  plano.
- Mantenha a espera de **até 1 minuto** entre ligar a chave e o cliente ver a mudança: é a
  reclamação mais provável logo depois da configuração.
- As imagens são da conta de demonstração da BeeFood. Não cite loja ou cliente de verdade em
  nenhum exemplo.
- **Não** publique o `fluxo-codigo.md` nem qualquer referência interna (nome de rota, de
  componente, de campo do JSON ou de tabela).

---

## Anexo — legendas das imagens (na ordem)

| Ordem | Arquivo (em `imagens-tratadas/`) | Tipo | Legenda |
|------:|----------------------------------|------|---------|
| 1 | `01-painel-aba-cardapios.png` | passo | A aba Cardápios do Cardápio Digital, com o segundo cardápio ligado no delivery e no presencial |
| 2 | `02-cliente-lista-completa.png` | passo | O cardápio do cliente no layout Lista completa, no computador e no celular |
| 3 | `03-cliente-navegacao-setores.png` | passo | O mesmo cardápio no layout Navegação por setores, no computador e no celular |

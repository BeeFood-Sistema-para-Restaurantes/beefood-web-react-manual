# texto-documentation.ia.md — #138 Painel de TV

> **O que é este arquivo:** o **texto pronto** (prompt) para colar no construtor de documentação
> do app e gerar o manual na interface do BeeFood. Copie o bloco abaixo da linha `---` e cole.

---

## PROMPT (copiar e colar)

Crie um manual novo, **"Painel de TV"**, no grupo de **Aplicativos** (categoria Presencial, junto
de Totem e Cardápio Digital Tablet), no slug `painel-tv`. É funcionalidade nova: não existe
página anterior para substituir.

**Leia APENAS os arquivos abaixo (não varra o resto do projeto):**

1. **Conteúdo do manual (use na íntegra):**
   `beefood-web-react-manual/manuais/painel-tv/painel-tv.md`

2. **Imagens (use estas 5, nesta ordem):**
   - `beefood-web-react-manual/manuais/painel-tv/imagens-tratadas/01-aplicativos-painel-tv.png`
   - `beefood-web-react-manual/manuais/painel-tv/imagens-tratadas/02-etapa-tvs.png`
   - `beefood-web-react-manual/manuais/painel-tv/imagens-tratadas/03-programacao-horarios.png`
   - `beefood-web-react-manual/manuais/painel-tv/imagens-tratadas/04-publicar-link-da-tv.png`
   - `beefood-web-react-manual/manuais/painel-tv/imagens-tratadas/05-tv-no-ar.png`

**NÃO leia** outros arquivos da pasta (`fluxo-codigo.md`, `MEMORIA.md`, `annotate.py`,
`capturar.py`, `conferir-setas.py`, `imagens-puras/`).

**Como montar a página:**

- Use o conteúdo do `painel-tv.md` exatamente como está (seções, textos e tabelas).
- Insira as 5 imagens na ordem acima, com as legendas da tabela no fim deste arquivo.
- Faça a apresentação das imagens **igual ao menu "Abrir Caixa"**.
- pt-BR, didático, **curto**: esta página é de propósito objetiva. Não acrescente seções, não
  detalhe cada opção de layout além das tabelas e não invente telas que o manual não mostra.
- A página é também a **porta de entrada de busca** para quem procura *painel de TV*, *cardápio
  na TV*, *menu board*, *cardápio digital na televisão*, *TV do balcão*. Mantenha o título, a
  primeira frase e os títulos de seção com essas palavras; não troque por sinônimos criativos.
- Mantenha o caminho **Aplicativos → Painel de TV** visível logo no começo: é por ele que o
  atendimento e o assistente de IA direcionam o cliente.
- Mantenha os três fatos que evitam chamado: a TV **entra sozinha, sem instalar e sem login**;
  **preço, estoque e produto inativo mudam sozinhos** (publicar só quando o painel muda); e a TV
  **não perde a conexão** quando é desligada.
- Mantenha o aviso de que o aplicativo **está sendo liberado por etapas** e que o recurso vale
  para **qualquer plano ativo**. Não transforme isso em restrição de plano.
- Mantenha os três jeitos de pôr a TV no ar (link completo, código em `beefood.app/tv` e QR
  Code) — é a dúvida número um de quem recebe o painel pronto.
- As imagens são da conta de demonstração da BeeFood; os códigos de TV que aparecem nelas são de
  teste. Não cite loja ou cliente de verdade em nenhum exemplo.
- **Não** publique o `fluxo-codigo.md` nem qualquer referência interna (nome de rota, de função
  do Supabase, de componente ou de tabela).

---

## Anexo — legendas das imagens (na ordem)

| Ordem | Arquivo (em `imagens-tratadas/`) | Tipo | Legenda |
|------:|----------------------------------|------|---------|
| 1 | `01-aplicativos-painel-tv.png` | passo | Aplicativos, com a busca e o cartão Painel de TV |
| 2 | `02-etapa-tvs.png` | passo | A etapa TVs: quantidade, arranjo na parede e nome de cada tela |
| 3 | `03-programacao-horarios.png` | passo | A etapa Programação, com um horário de almoço e as telas de cada TV |
| 4 | `04-publicar-link-da-tv.png` | passo | A etapa Publicar, com o código e o link de cada TV |
| 5 | `05-tv-no-ar.png` | contexto | Uma TV mostrando o painel publicado |

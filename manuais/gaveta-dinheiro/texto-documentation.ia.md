# texto-documentation.ia.md — #55 Gaveta de dinheiro

> **O que é este arquivo:** o **texto pronto** (prompt) para colar no construtor de documentação
> do app e gerar o manual na interface do BeeFood. Copie o bloco abaixo da linha `---` e cole.

---

## PROMPT (copiar e colar)

Atualize o manual **"Gaveta de dinheiro"** que já existe em **Configuração** (grupo de
Impressão), no slug `gaveta-dinheiro`. **Substitua o conteúdo inteiro**: a página atual diz que
a gaveta só abre pelo driver da impressora, e isso deixou de ser verdade no módulo de impressão
1.0.6.2.

**Leia APENAS os arquivos abaixo (não varra o resto do projeto):**

1. **Conteúdo do manual (use na íntegra):**
   `beefood-web-react-manual/manuais/gaveta-dinheiro/gaveta-dinheiro.md`

2. **Imagens (use estas 7, nesta ordem):**
   - `beefood-web-react-manual/manuais/gaveta-dinheiro/imagens-tratadas/01-como-funciona.png`
   - `beefood-web-react-manual/manuais/gaveta-dinheiro/imagens-tratadas/02-impressoras-cadastradas.png`
   - `beefood-web-react-manual/manuais/gaveta-dinheiro/imagens-tratadas/03-card-gaveta-dinheiro.png`
   - `beefood-web-react-manual/manuais/gaveta-dinheiro/imagens-tratadas/04-impressora-caixa.png`
   - `beefood-web-react-manual/manuais/gaveta-dinheiro/imagens-tratadas/05-driver-antigo-windows.png`
   - `beefood-web-react-manual/manuais/gaveta-dinheiro/imagens-tratadas/06-caixa-abrir-gaveta.png`
   - `beefood-web-react-manual/manuais/gaveta-dinheiro/imagens-tratadas/07-historico-gaveta.png`

**NÃO leia** outros arquivos da pasta (`fluxo-codigo.md`, `MEMORIA.md`, `annotate.py`,
`capturar.py`, `diagrama.py`, `conferir-setas.py`, `imagens-puras/`).

**Como montar a página:**

- Use o conteúdo do `gaveta-dinheiro.md` exatamente como está (seções, textos e tabelas).
- Insira as 7 imagens na ordem acima, com as legendas da tabela no fim deste arquivo.
- **Faça a apresentação das imagens igual aos outros manuais de Impressão.**
- A **imagem 1 é um desenho**, não uma captura de tela: ela explica a parte física
  (sistema → impressora → gaveta) e deve aparecer logo na primeira seção, em tamanho cheio.
- pt-BR, direto ao ponto; o leitor é o **lojista e o operador de caixa**, não o técnico.
- Mantenha em destaque, porque é o que evita chamado: o sistema avisa **"Comando enviado para
  a gaveta"** e nunca *"gaveta aberta"*; quem confere se destravou é a pessoa.
- Mantenha a seção **"O que o sistema não faz"** inteira, sem suavizar.
- **Não** publique o `fluxo-codigo.md` nem qualquer referência interna.

---

## Anexo — legendas das imagens (na ordem)

| Ordem | Arquivo (em `imagens-tratadas/`) | Tipo | Legenda |
|------:|----------------------------------|------|---------|
| 1 | `01-como-funciona.png` | desenho | Como a gaveta abre — o BeeFood manda a ordem, a impressora dá o pulso |
| 2 | `02-impressoras-cadastradas.png` | passo | Configuração → Impressão, com a lista de impressoras cadastradas |
| 3 | `03-card-gaveta-dinheiro.png` | passo | O cartão Gaveta de Dinheiro, no cadastro da impressora |
| 4 | `04-impressora-caixa.png` | passo | O campo Impressora Caixa, nas configurações avançadas |
| 5 | `05-driver-antigo-windows.png` | contexto | A opção de gaveta no driver da impressora, no Windows |
| 6 | `06-caixa-abrir-gaveta.png` | passo | A tela do Caixa, com o botão ABRIR GAVETA |
| 7 | `07-historico-gaveta.png` | passo | O histórico, filtrado pelas aberturas de gaveta |

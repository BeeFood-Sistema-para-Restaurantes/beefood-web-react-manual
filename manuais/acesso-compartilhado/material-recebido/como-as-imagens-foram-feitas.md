# Como estas imagens foram feitas

São de duas naturezas diferentes, e isso muda o quanto você pode confiar nelas.

## Os `email-*.png` são o e-mail de verdade

O HTML de origem (`../fontes/email-*.html`) foi gerado por
`../gerar-emails.js`, que chama o **mesmo `renderEmailHtml`** do servidor sobre
os **mesmos `src/templates/*.hbs`** usados em produção. Mudou o template, roda o
script de novo e a imagem acompanha.

O que é fictício ali são só os dados do contexto (nome, empresa, token) — nunca
o texto, o leiaute ou as cores.

## Os `tela-*.png` são mockups fiéis

O front (`beefood-web-react`) não é alterado por este repositório, então as
telas foram remontadas em HTML a partir dos componentes reais: os textos são
copiados palavra por palavra e as cores vêm dos tokens do `src/index.css` do
front, convertidos de HSL para hex em `../fontes/_estilo.css`.

Então: **texto e cor confiáveis; pixel não**. Espaçamento, sombra e arredondamento
podem estar levemente diferentes do produto rodando. Cada HTML diz, num
comentário no começo, qual componente ele imita.

## Dados fictícios, sempre

Nenhuma imagem pode ter pessoa ou empresa de verdade — elas vão para material
público. O elenco é fixo e está documentado em `../telas.md`: Carlos Dias,
Maria Souza, Juliana Alves, Pizzaria do Centro, Hamburgueria da Praça e Sabor
Caseiro Delivery. Se precisar de um exemplo novo, invente dentro desse elenco.

## Refazendo uma imagem

1. Se for e-mail, regere o HTML:

   ```
   node docs/compartilhar-conta/manual/gerar-emails.js
   ```

2. Suba o servidor local. O navegador bloqueia CSS em `file://`, então abrir o
   HTML direto do disco sai sem estilo nenhum:

   ```
   node docs/compartilhar-conta/manual/servir.js
   ```

3. Abra `http://127.0.0.1:5599/fontes/<arquivo>.html`.

4. Capture com estas medidas, que são as das imagens atuais:

   | Tipo | Largura da janela | Escala | O que capturar |
   |---|---|---|---|
   | E-mail | 760 px | 2× | o elemento `body > table` |
   | Tela | 1280 px | 2× | o elemento `body` |

   Capturar **o elemento** e não a janela é o que evita a faixa branca em volta e
   o corte no meio do conteúdo. A escala 2× é para o texto não ficar borrado
   quando o manual for lido com zoom.

5. Salve com o mesmo nome do HTML, trocando a extensão.

## Inventário

| Arquivo | Origem |
|---|---|
| `email-1-criar-senha.png` | `convidado_convite.hbs` |
| `email-2-aviso-conta-ligada.png` | `convidado_acesso_liberado.hbs` (com conta própria) |
| `email-3-aviso-mais-uma-empresa.png` | `convidado_acesso_liberado.hbs` (sem conta própria) |
| `email-4-redefinir-senha.png` | `convidado_recuperar_senha.hbs` |
| `email-5-acesso-encerrado.png` | `convidado_acesso_revogado.hbs` |
| `tela-1-lista-acessos.png` | `AcessosCompartilhados.tsx` + `ListaConvidados.tsx` |
| `tela-2-convidar.png` | `DialogConvidar.tsx` + `GrupoAcessoSelect.tsx` |
| `tela-3-respostas-do-convite.png` | `regras.ts` sobre as respostas de `convidadoPOST.js` |
| `tela-4-criar-senha.png` | `ConvidadoDefinirSenha.tsx` |
| `tela-5-seletor-de-ambiente.png` | `ComboboxAmbiente.tsx` + `FaixaConvidado.tsx` |
| `tela-6-trocar-ambiente.png` | `ModalTrocarAmbiente.tsx` |
| `tela-7-esqueci-minha-senha.png` | `DialogRecuperarSenha.tsx` |

# Fluxo de código — Painel de TV (#138)

Leitura de `beefood-web-react` em 28/12/2026 (HEAD `6b9a840`). Serve para saber o que a
tela grava de verdade antes de fotografar — **não** é material de publicação.

## Onde mora

| Parte | Arquivo |
|-------|---------|
| Cartão em Aplicativos | `src/data/appCategories.ts` (categoria `presencial`) |
| Rotas | `src/App.tsx`: `/painel-tv`, `/painel-tv/:id`, `/tv/conectar/:codigo` |
| Lista e editor | `src/pages/PainelTv.tsx` |
| Etapas | `src/components/painel-tv/Etapa{Tvs,Conteudo,Layout,Programacao,Publicar}.tsx` |
| Regras compartilhadas | `supabase/functions/_shared/painelTv.ts` |
| API do editor | `supabase/functions/painel-tv/index.ts` (sessão assinada) |
| API da TV | `supabase/functions/tv-publica/index.ts` (só o código, sem login) |
| Página da TV | `tv.html` + `src/tv/` (pacote ES2015 separado, para o navegador da TV) |

As regras de montagem de tela vivem **uma vez só**, no `_shared/painelTv.ts`, e são usadas
pelo servidor, pelo editor e pela TV — por isso a prévia do editor não difere do que a TV
mostra.

## Números que o manual afirma

| Afirmação do manual | Onde se comprova |
|---------------------|------------------|
| De 1 a 6 TVs | `TV_MAX = 6` (`_shared/painelTv.ts`) |
| Até 12 horários | `c.horarios.length < 12` (`EtapaProgramacao.tsx`) |
| Até 20 telas por TV | `l.length < 20` (`EtapaProgramacao.tsx`) |
| Tempo de 3 s a 600 s | componente `Tempo` (`EtapaProgramacao.tsx`) |
| Código de 6 caracteres | `codigoValido` = `/^[2-9A-HJ-NP-Z]{6}$/`; o alfabeto `LETRAS_CODIGO` tira 0/O e 1/I para facilitar o controle remoto |
| TVs abertas mudam em até 30 s | `BUSCAR_MS = 30_000` em `src/tv/main.tsx` |
| Preço e estoque mudam sozinhos | o pacote da TV é remontado a cada busca, a partir do catálogo |
| A TV entra sem login | `tv-publica` autentica pelo **código**, e grava `ultimo_sinal` (daí *No ar*, *Sem sinal há…*, *Nunca conectou*, com corte em 120 s) |
| Arte: JPG/PNG até 10 MB, MP4 até 50 MB | dica do `EnviarMidia` em `EtapaLayout.tsx` |

## Gravação

`useRascunho` (em `PainelTv.tsx`) salva **sozinho** 900 ms depois da última mudança, um
envio por vez, e grava de novo ao sair da tela. Daí o aviso *Salvo / Salvando / Não
salvou* ao lado do nome do painel. `publicar()` grava antes de publicar e só então chama
`acao: 'publicar'`; `pendencias(c)` bloqueia o botão enquanto faltar cardápio, setor ou
mídia.

## Quem enxerga o aplicativo

O cartão está com `exigePlanoPago: true` e `hideIfNotAllowed: true` em
`src/data/appCategories.ts`: aparece para **qualquer plano ativo**, exatamente o que o
manual afirma, e some de *Aplicativos* em conta sem plano. A rota `/painel-tv` exige, além
disso, a permissão `presencial.painelTv` do grupo de acesso, e a própria página da TV
confere o plano ao abrir (`supabase/functions/_shared/planoTv.ts`): sem plano, a TV fica
apagada.

Durante a produção deste manual o cartão esteve preso a `allowedEmpresas: [38311]`, para
que o manual existisse antes da liberação. Isso é combinação interna e **não entra no
manual** — o recurso é liberado para todo mundo junto com a publicação.

## O que não entrou no manual

- Remoção de fundo das fotos por IA (`acao: 'recortar'`), que é processo de fila e merece
  manual próprio se virar assunto.
- `LeituraDistancia`, o medidor de legibilidade da etapa Layout.
- Pareamento por QR Code visto do lado da TV (`pedirPareamento`/`verPareamento`, 10 min de
  validade, renovação por 1 h) — o manual diz só o que o lojista faz.

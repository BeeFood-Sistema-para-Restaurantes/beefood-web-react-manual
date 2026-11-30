# fluxo-codigo.md — #55 Gaveta de dinheiro (uso interno, NÃO publicar)

Lido no `beefood-web-react` em `8ec7e6a` e conferido na sandbox (`empresaID 38311`,
`filialID 39202`). A versão anterior deste manual dizia que *"não existe campo gaveta em
Configuração do BeeFood web"* — passou a existir no módulo de impressão **1.0.6.2**, e é
isso que o manual novo documenta.

## Onde mora

| Camada | Arquivo |
|---|---|
| Quem abre | `src/hooks/useGavetaDinheiro.ts` — `abrir()` e `temGaveta()` |
| Comando no servidor local | `src/lib/impressao-service.ts` — `abrirGaveta()`, `POST {impressaoApi}/api/abrirGaveta` |
| Mensagens | `src/lib/impressao-service.ts` — `MENSAGEM_GAVETA` |
| Auditoria | `src/lib/gaveta-auditoria.ts` — `POST /api/empresa2/gavetaAbertura`, *fire-and-forget* |
| Cartão no cadastro | `src/components/ModalEditarImpressora.tsx` (cartão em ~807-845; senha de gerente em ~1021-1028) |
| Botão do caixa | `src/components/CaixaVerModal.tsx` (~806-816) |
| Gatilhos automáticos | `src/hooks/useModalPagamentosLogic.ts` (venda em dinheiro), `src/hooks/useCaixaFecharDetalhes.ts` (fechamento), `src/components/CaixaOperacaoManualModal.tsx` (sangria e acréscimo) |

## A regra que decide tudo: `resolverImpressoraDaGaveta`

```ts
const configurada = getConfigValue('caixaPrinterCupom') ?? null;
if (!configurada || configurada === 'perguntar') return null;
// ...
return alvo?.gavetaAtiva === true ? configurada : null;
```

Duas consequências que o manual precisa dizer, e que o briefing não trazia:

1. **Não há *fallback* para a impressora padrão.** O `resolverImpressora()` usado para
   imprimir cai na impressora de delivery quando a de caixa está vazia; este aqui **não**.
   Deixar *Impressora Caixa* em `perguntar` ("Impressora padrão") imprime o cupom e nunca
   abre a gaveta — é o Passo 3 do manual.
2. **O cartão sem salvar não vale**, porque `gavetaAtiva` é lido da lista de impressoras do
   usuário, não do formulário. A exceção é o **TESTAR GAVETA**, que manda `gavetaAtiva: true`
   com o modelo e a porta do formulário: ele funciona antes de salvar, e por isso a ordem do
   manual é ligar a chave, testar, salvar.

## O cache de um dia, que esconde o botão

`src/lib/impressora-usuario-cache.ts` guarda a lista em `localStorage`
(`impressoras_usuario_cache`) por 24 h. `src/hooks/useImpressoras.ts` (~245-250) limpa o
cache ao salvar — **só no navegador que salvou**. Em outro computador, o botão **ABRIR
GAVETA** pode não aparecer até expirar ou até o `clearSession()` do *Sair*, que faz
`localStorage.clear()`. É a nota do Passo 3.

## Mensagens e auditoria

`StatusGaveta` é `aberto | desligada | modelo_sem_suporte | erro | sem_conexao`, e nenhuma
mensagem afirma que a gaveta abriu. O `sem_conexao` reusa
`MENSAGEM_FALHA_CONEXAO.sem_servidor`, que na tela fala em **BeeFood Central** enquanto o
cartão da mesma tela chama o agente de **BeeImpressão** — divergência de produto, anotada
para o dono; o manual não repete nenhum dos dois nomes.

Os gatilhos automáticos chamam `abrirGaveta({ ..., silencioso: true })`: sucesso não dá
*toast*, falha dá sempre. A auditoria manda `evento` (`VENDA_DINHEIRO`, `FECHAR_CAIXA`,
`MOVIMENTO_CAIXA`, `MANUAL`, `TESTE`), o `status` cru do servidor local, o valor, o caixa e
quem autorizou; o `motivo` vai como `impressora | motivo`. Quem decide o que não registrar
(venda em dinheiro bem-sucedida) é o servidor.

Modelos sem comando: `ACBR_MODELOS` 6 (`EscEpsonP2`) e 12 (`Externo`).

## O que não dá para provar na sandbox

Não existe Windows com `localhost:1316` aqui, então toda tentativa real responde
`sem_conexao`. O que foi provado de verdade: a chave salva (`gavetaAtiva=True` na POS-58C),
o `caixaPrinterCupom` gravado, o botão **ABRIR GAVETA** aparecendo no caixa aberto, o
gerente passando direto sem senha, e a auditoria registrando a falha com o escudo de
liberação. O pulso elétrico em si está no desenho, não em captura.

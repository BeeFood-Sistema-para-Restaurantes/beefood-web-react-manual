# fluxo-codigo.md — #135 Acesso compartilhado (uso interno, NÃO publicar)

Duas fontes, e elas não concordam em tudo:

1. **O material do dono** (`material-recebido/`), escrito a partir do código do servidor e
   dos templates de e-mail. É a fonte de tudo o que depende de convidar gente de verdade.
2. **O front** `beefood-web-react` em `origin/main` (`8e415b3`), lido direto, mais um smoke
   teste contra a API de produção na empresa de testes (`empresaID 38311`, `filialID 39202`,
   `usuarioID 88711`).

O que o smoke teste mediu está na seção final — e ele achou uma divergência que mudou o
manual.

## Onde mora

| Camada | Arquivo |
|---|---|
| A tela | `src/pages/AcessosCompartilhados.tsx` — renderizada como **aba** de Configuração → Usuários (`/usuarios?tab=acessos-compartilhados`); a rota antiga redireciona para lá |
| Lista e selos | `src/components/convidado-gestao/ListaConvidados.tsx`, `regras.ts` (`ROTULO_SITUACAO`, `situacaoConvidado`, `acoesConvidado`) |
| Convite | `src/components/convidado-gestao/DialogConvidar.tsx`, `GrupoAcessoSelect.tsx`, `BotaoConvidar.tsx` |
| Diálogos de ação | `DialogRevogar.tsx`, `DialogGrupoAcesso.tsx`, `DialogConfirmarContaExistente.tsx` |
| API | `src/lib/api/convidadoGestao.ts` e os tipos em `src/types/convidado.ts` |
| Quem vê a aba | `src/utils/acessosCompartilhadosLiberacao.ts` + `canViewSubmenuItem('configuracao', 'acessosCompartilhados')` |
| Lado do convidado | `src/pages/convidado/`, `src/components/convidado/`, `src/lib/convidadoSessao.ts`, `src/lib/entrarEmpresaConvidado.ts` |
| Login | `src/pages/Login.tsx` — tenta `POST /datasnap/rest/tusuario/validaBeeFood` e, se falhar, `POST /api/convidado/login` |

## As rotas

| Rota | O que faz |
|---|---|
| `GET /api/empresa2/convidados/{empresaID}/{usuarioID}` | lista `convidados` **e** os `gruposAcesso` da empresa |
| `POST /api/empresa2/convidado/{empresaID}/{usuarioID}` | convida (`email`, `nome`, `telefone?`, `grupoAcessoID`, `confirmarExistente?`) |
| `POST /api/empresa2/convidado/permissoes/...` | troca o grupo de acesso |
| `POST /api/empresa2/convidado/revogar/...` | encerra o acesso |
| `POST /api/empresa2/convidado/reativar/...` | reativa |
| `POST /api/empresa2/convidado/reenviar/...` | reenvia o convite |
| `POST /api/convidado/login` | login da pessoa convidada; devolve `empresas` e `empresaPadraoID` |
| `GET /api/convidado/empresas` | o que aquela pessoa enxerga (usa o token de convidado) |

## A liberação é por empresa

```ts
const EMPRESAS_ACESSOS_COMPARTILHADOS = [107, 38311];
```

Em desenvolvimento libera para todas; em produção, só para as da lista. Por isso o manual
diz, em caixa de aviso, que a aba pode ainda não aparecer — o mesmo cuidado do cartão da API
Aberta no #134. Além da liberação, a aba depende de `canViewSubmenuItem`, e as ações de
escrita dependem de `isSubmenuItemEnabled`: usuário comum não vê a tela.

## Os três selos saem de dois campos

```ts
situacaoConvidado = !ativo ? 'revogado' : (contaAtivada ? 'ativo' : 'pendente')
```

| Selo na tela | Campos |
|---|---|
| **Ativo** | `ativo && contaAtivada` |
| **Aguardando criar a senha** | `ativo && !contaAtivada` |
| **Acesso revogado** | `!ativo` |

`temContaPropria` só muda a ajuda do selo *Ativo* (*"Esta pessoa já usa o BeeFood com este
e-mail e entra com a senha dela."*). E `outrasEmpresas` é **número**, não lista — o servidor
nunca devolve quais são.

## O que o smoke teste mediu (05/12/2026)

`python3 capturar.py smoke`, contra a empresa de testes:

```
POST /api/empresa2/convidado/38311/88711   (sem confirmarExistente)
  -> 200 {resultado: true, contaNova: true, contaAtivada: true, emailEnviado: true,
          usuarioID: 139564, convidado: {convidadoID: 8, ...},
          mensagem: "... já usa o BeeFood com esse e-mail e já tem acesso a ..."}
```

Três conclusões, e a primeira é a que mudou o manual:

1. **O servidor não pede confirmação.** O front tem o
   `DialogConfirmarContaExistente.tsx` (*"Este e-mail já tem uma conta no BeeFood"*),
   disparado por `409` com `precisaConfirmar`. O servidor respondeu `200` e liberou direto —
   ou seja, hoje esse diálogo não aparece. O manual segue o material: confirma e o acesso
   está valendo, sem etapa extra. Se o `409` voltar a sair, o passo entra no manual.
2. **Um convite criou duas linhas.** A lista tinha 0 acessos e passou a ter 2 para o mesmo
   e-mail (grupos *Administrador* e *Acesso Estoque*). O caso é de borda — o e-mail era o do
   próprio login da empresa — e está anotado na `MEMORIA.md` com o estrago que causou.
3. **`emailEnviado: true`** confirma que o envio é parte da resposta do convite, como o
   material descreve; é dele que sai o alerta vermelho quando volta `false`.

## O que o manual não diz, de propósito

- Nome de componente, rota e tabela: o leitor é o lojista.
- O catálogo das cinco respostas do convite (`tela-3` do material) não vai como imagem; as
  frases entram no texto, no lugar em que cada uma acontece. É o que o próprio material
  recomenda.
- O link do convite leva token porque o e-mail é o único dado que identifica quem foi
  convidado. O manual explica o *porquê* em uma frase, sem falar de token de sessão.

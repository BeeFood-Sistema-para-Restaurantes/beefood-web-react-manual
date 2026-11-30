# MEMORIA.md — #55 Gaveta de dinheiro (refeito em novembro/2026)

## O pedido

O dono passou o briefing do recurso novo e três instruções:

> *"crie um novo manual sobre gaveta de dinheiro. aqui vc não tem como testar de fato,
> apenas confiar na configuração e mostrar como funciona de fato. seja resumido sem
> exagero. ilustre as funções vs impressora + gaveta numa imagem feita a mão, para
> exemplificarmos as ações do sistema e como funciona de forma fácil."*

## Por que refez a pasta, e não criou outra

O slug de publicação é o mesmo (`gaveta-dinheiro`, grupo de Impressão) e o conteúdo antigo
— *"não existe campo gaveta em Configuração do BeeFood web"*, com o print do driver da
Control iD — é exatamente o que o recurso novo manda **desfazer**. Criar pasta nova
deixaria duas páginas se contradizendo. A imagem antiga do fabricante continua na pasta,
renomeada, servindo ao Passo 4: voltar a opção *Cash drawer* para *No cash drawer present*,
senão a gaveta abre duas vezes.

## O desenho à mão (`diagrama.py`)

Primeira vez que um manual da casa publica imagem **desenhada**, e a regra geral continua
valendo: nada de desenho onde existe tela. Aqui a metade física — ordem do sistema, pulso
da impressora, gaveta destravando — não tem tela nenhuma para fotografar, e é justamente a
parte que gera chamado. O desenho sai direto em `imagens-tratadas/01-como-funciona.png`,
sem pura: a fonte da verdade é o script, e rodar duas vezes dá os mesmos bytes.

Três coisas que ele aprendeu no caminho e que valem para o próximo desenho:

- Compartimento de gaveta desenhado **acima** de uma caixa fechada lê como funil, e caixa
  escura em cima de bandeja clara lê como notebook. O que resolveu foi bandeja isométrica
  **na frente** do corpo escuro.
- Círculo com um traço dentro lê como ícone de liga/desliga, não como fechadura — e a chave
  da gaveta é o primeiro item da lista de verificação. Virou `fechadura()`, com a fenda
  saindo por baixo do círculo.
- Rótulo de duas linhas encosta na borda do cartão vizinho. Os rótulos ficaram de uma
  palavra (`ordem`, `pulso`), e a frase longa desceu para a faixa âmbar do pé.

## O que foi provado na sandbox, e o que não dá para provar

Não existe Windows com servidor de impressão local aqui, então **nenhuma captura mostra a
gaveta abrindo** — e nenhum *toast* de sucesso foi forjado para a foto. O que a sandbox
provou de verdade:

- a chave do cartão **Gaveta de Dinheiro** salva (`gavetaAtiva=True` na POS-58C);
- o campo **Impressora Caixa** gravado no computador;
- o botão **ABRIR GAVETA** aparecendo no modal do caixa aberto (ele não existe sem os dois
  passos acima);
- usuário gerente abrindo sem senha, pela regra do `ModalValidarSenhaGerente`;
- o histórico registrando a tentativa **que falhou**, com o escudo da liberação — que é a
  prova de que toda falha fica registrada e de que o autorizador é guardado.

A captura `99-teste-sem-servidor.png` foi descartada de propósito: era a mensagem de erro
da sandbox, que diz respeito ao ambiente e não ao recurso.

## Armadilhas de captura (as duas novas estão na memória geral)

- **Modal promocional BEE BLACK** cobre a tela inteira com `bg-black/80` e engole todo
  clique; o erro aparece longe, como *elemento não encontrado* no lápis da impressora. O
  botão de fechar se chama `Close`. A barra de campanha no topo fecha por
  `button[aria-label="Fechar por 48 horas"]`.
- **`config_cache` no `localStorage` é comprimido e cifrado** (`src/utils/configCache.ts`):
  ler de fora devolve nulo e dá a impressão de que nada está configurado. Quem diz a
  verdade é a tela — o `capturar.py` lê o texto do select.
- **"Configurações avançadas" é alterna**: decidir pelo rótulo visível, nunca clicar duas
  vezes.
- O painel do select Radix **abre para cima** e cobre o rótulo que a seta precisa marcar.
  A captura do Passo 3 é do estado já escolhido, com o painel fechado.

## Setas medidas, não estimadas

`python3 capturar.py medir` imprime a caixa de cada elemento multiplicada por 1,5 (o
`device_scale_factor` da captura). As coordenadas do `annotate.py` saíram daí, em pixel da
pura, com o recorte aplicado depois de desenhar. Economizou as duas ou três rodadas de
ajuste de seta no olho que os manuais anteriores gastaram.

## Imagens

| Arquivo | Tipo | O que mostra |
|---|---|---|
| `01-como-funciona.png` | desenho | As cinco ações do sistema, a impressora com a porta DK e a gaveta destravando |
| `02-impressoras-cadastradas.png` | passo | Configuração → Impressão, o lápis da impressora do caixa |
| `03-card-gaveta-dinheiro.png` | passo | O cartão Gaveta de Dinheiro: chave, TESTAR GAVETA e SALVAR |
| `04-impressora-caixa.png` | passo | O campo Impressora Caixa, nas configurações avançadas |
| `05-driver-antigo-windows.png` | contexto | A opção Cash drawer no driver do Windows, a que precisa ser desfeita (arte do fabricante) |
| `06-caixa-abrir-gaveta.png` | passo | A tela do Caixa: sangria, acréscimo, ABRIR GAVETA e fechar caixa |
| `07-historico-gaveta.png` | passo | O histórico filtrado por Gaveta, com o escudo da liberação |

## Status

Concluído — aguardando publicação do dono. A sandbox foi devolvida ao estado anterior
(`python3 capturar.py limpar`: chave desligada na POS-58C e *Impressora Caixa* de volta em
*Impressora padrão*).

# Roteiro de teste pelo painel

Para conferir o fluxo com as mãos, do jeito que o cliente faz. Quem quiser só
ver o fluxo narrado, sem clicar em nada, use o
`teste-explicativo.js` (ver `README.md`).

**Use ambiente de teste.** Convidar dispara e-mail de verdade para o endereço
informado.

## O que você precisa antes

- Duas empresas em que você seja **gerente** ou usuário principal — uma para
  convidar, outra para mostrar a troca de ambiente.
- Um e-mail que **já seja login do BeeFood** (o seu, por exemplo).
- Um e-mail que **nunca** tenha sido usado no BeeFood, mas cuja caixa você
  consiga abrir.
- Cada empresa com ao menos um **grupo de acesso** criado (Configuração →
  Usuários).

## Parte 1 — Quem já usa o BeeFood entra sem criar senha

1. Entre na empresa A e abra **Acessos compartilhados**.
2. **Convidar pessoa** com o e-mail que já é login do BeeFood. Escolha um grupo
   de acesso e confirme.
3. ✅ A mensagem diz que a pessoa **já tem acesso** — não fala de criar senha.
4. ✅ A linha aparece na lista com o selo **Ativo**, não "Aguardando criar a
   senha".
5. ✅ Na caixa de e-mail chega um **aviso**, sem botão de confirmar e sem link de
   criar senha.
6. Saia e entre no BeeFood com aquele e-mail e a **senha que você já usava**.
7. ✅ Entrou. No topo apareceu o **seletor de ambiente**.
8. Troque para a empresa A pelo seletor.
9. ✅ O painel recarregou com os dados da empresa A, e apareceu a faixa *"Acesso
   compartilhado — você está operando ..."*.
10. ✅ Os menus são os do **grupo de acesso que a empresa A escolheu**, não os da
    sua empresa.

> Se em algum momento o sistema pedir para criar senha a esse e-mail, **é
> defeito** — foi exatamente o problema corrigido em 05/12/2026.

## Parte 2 — Convite de e-mail novo

1. Na empresa A, **Convidar pessoa** com o e-mail que nunca usou o BeeFood.
2. ✅ A mensagem diz *"O acesso vale assim que ela criar a senha."*
3. ✅ A linha aparece com o selo **Aguardando criar a senha** e *Último acesso:
   Nunca acessou*.
4. Abra a caixa e clique em **CRIAR MINHA SENHA**.
5. ✅ Abriu a tela "Crie sua senha". Defina uma senha de 8+ caracteres, com letra
   e número.
6. ✅ Ao salvar, você **entrou no painel** direto, sem passar pelo login.
7. Volte à lista como lojista e atualize.
8. ✅ O selo virou **Ativo**.
9. Clique no link do e-mail **outra vez**.
10. ✅ Ele não funciona mais: a tela oferece **"Receber novo link"**.

## Parte 3 — A mesma pessoa em mais uma empresa

1. Entre na empresa B e convide o **mesmo e-mail novo** da parte 2.
2. ✅ Acesso liberado na hora: a mensagem diz que a pessoa já tem conta e vai ver
   a empresa na próxima vez que entrar.
3. ✅ O e-mail que chega é **aviso**, não convite — ela **não** cria senha de
   novo.
4. Entre com aquele e-mail.
5. ✅ As duas empresas aparecem no seletor, cada uma com o seu grupo de acesso.

## Parte 4 — Senha única nas duas pontas

1. Com o e-mail da parte 1 (o que já era login do BeeFood), use **Esqueci minha
   senha** no login.
2. ✅ A tela responde com uma frase neutra de confirmação.
3. Abra o link do e-mail e defina uma **senha nova**.
4. ✅ A senha nova entra no login do painel da sua empresa.
5. ✅ E também abre a empresa A pelo seletor de ambiente, sem pedir nada.

> É uma senha só. Se a senha nova funcionar num lugar e não no outro, as duas
> pontas dessincronizaram — é defeito.

## Parte 5 — Encerrar e liberar de novo

1. Na empresa A, no menu da linha, **Encerrar acesso**.
2. ✅ O selo virou **Acesso revogado** e a linha continua na lista.
3. ✅ A pessoa recebeu o e-mail *"Seu acesso em ... foi encerrado"*.
4. Entre com o e-mail da pessoa.
5. ✅ A empresa A **não aparece** mais no seletor; as outras continuam.
6. Na empresa A, libere o acesso de novo pelo menu da linha.
7. ✅ A mensagem diz que a pessoa **voltou a ter acesso**.
8. ✅ Ela entra sem criar senha nenhuma.

## Parte 6 — Quem pode mexer nisso

1. Entre na empresa A com um usuário **não gerente** e sem grupo que permita.
2. ✅ A tela **Acessos compartilhados** não está disponível para ele.

---

## Se algo falhar

Para ver o estado do acesso compartilhado no banco, agora:

```
node docs/compartilhar-conta/manual/estado-atual.js
```

Ele mostra as identidades, quem tem senha, quem tem convite pendente e as linhas
de `_Usuario` ligadas ao chaveiro. Para a conferência completa de integridade,
use `../sql/99-verificacao.sql`.

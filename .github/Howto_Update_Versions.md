# Gestão de configuração e atualização de versões
 
Este documento descreve como manter a tradução em português (`flaviobeck/book-writer-skill-ptbr`) e como incorporar novas versões da origem (`kshanxs/book-writer-skill`). Ele existe apenas na branch `release`, em `.github/.Howto_Update_Versions.md`.
 
Os passos podem ser feitos pela interface web do GitHub e pelo GitHub Desktop. Quando um passo depende de um deles, isso está indicado.
 
## Estrutura de branches
 
| Branch | Nasce de | Tipo | Função |
|---|---|---|---|
| `main` | origem (Sync fork) | Permanente | Espelho da origem. Nunca recebe edições. |
| `dev` | `main` | Permanente | Onde as modificações são feitas. |
| `release` | `dev` | Permanente | Branch padrão do repositório. Recebe da `dev` apenas modificações estáveis. |
| `test-<descrição>` | `dev` | Temporária | Criada só quando um teste exige correções. As correções voltam para a `dev` e a branch é apagada. |
 
```
origem --(Sync fork)--> main --(merge)--> dev --(PR)--> release
                                           ^  |
                                           |  +--(branch temporária test-...)
                                           +--(PR: correções)--+
```
 
A `main`, a `dev` e a `release` são permanentes. Elas não são recriadas nem apagadas a cada versão.
 
## Numeração das versões
 
As versões da `release` carregam a versão da origem em que se baseiam, seguida de dois contadores próprios:
 
```
<versão da origem>-ptbr.<melhorias>.<correções>
```
 
Exemplos:
 
| Situação | Tag na `release` |
|---|---|
| Primeira tradução, baseada na origem 3.0 | `3.0-ptbr.1.0` |
| Correção de bug | `3.0-ptbr.1.1`, `3.0-ptbr.1.2` |
| Melhoria nova (zera as correções) | `3.0-ptbr.2.0` |
| Correção sobre essa melhoria | `3.0-ptbr.2.1` |
| Origem lança a 3.1 e ela é incorporada | `3.1-ptbr.1.0` |
 
Regras da numeração:
 
- A parte antes de `-ptbr` é a versão da origem, escrita como a origem a escreve (se ela lançar `3.0.1`, a tag fica `3.0.1-ptbr.1.0`).
- O primeiro contador (melhorias) aumenta a cada melhoria e zera o segundo.
- O segundo contador (correções) aumenta a cada correção.
- Quando uma versão nova da origem é incorporada, os dois contadores voltam para `1.0`.
 
Existe um segundo marcador, na `main`: a tag `origem-<versão>` (ex.: `origem-3.0`), apontando para o commit da origem daquela versão (ex.: `e2080f8`). Ela indica o último ponto da origem já incorporado na `dev` e é usada para listar o que a origem mudou.
 
## Convenção de nomes
 
- **Tag na `release`:** `<versão da origem>-ptbr.<melhorias>.<correções>` (ex.: `3.0-ptbr.1.0`)
- **Tag na `main`:** `origem-<versão>` (ex.: `origem-3.0`)
- **Branches permanentes:** `main`, `dev`, `release`
- **Branches temporárias de teste:** `test-<descrição>` (ex.: `test-links-instalacao`)
 
Na descrição de cada release, informe o commit da origem e o que mudou. Exemplo: "Baseada na origem 3.0 (e2080f8). Corrige links da instalação."
 
## Configuração inicial (uma vez)
 
1. Na `main`, confirme a mensagem "This branch is up to date with kshanxs/book-writer-skill:main".
2. **Marcar o ponto da origem.** No GitHub Desktop, com a `main` selecionada, abra a aba **History**, clique com o botão direito no último commit (ex.: `e2080f8`) e escolha **Create Tag**, com o nome `origem-3.0`. Depois, clique em **Push origin** para enviar a tag. Pela linha de comando:
   ```
   git tag origem-3.0 e2080f8
   git push origin origem-3.0
   ```
3. **Criar ou renomear a `dev`.**
   - Se ainda não existe, crie a `dev` a partir da `main`.
   - Se existir uma branch de trabalho com versão no nome (ex.: `dev-ptbr-3.0-e2080f8`), renomeie-a para `dev` na página de branches do GitHub (ícone de lápis). Depois, no GitHub Desktop, faça **Fetch**, apague a branch local antiga e faça checkout da nova.
4. **Apagar branches de teste antigas.** Se existir uma branch como `test-ptbr-3.0-e2080f8` cujas correções já foram mescladas na `dev`, apague-a. Branches de teste são temporárias.
5. A `release` é criada na primeira versão (próxima seção), caso ainda não exista.
 
## Como testar (em um clone novo)
 
Os testes geram arquivos que não vão para o Git (compilados, caches). Para não sujar o clone principal, todo teste é feito em um **clone novo, em uma pasta nova**, apagada ao final.
 
1. **Clonar em uma pasta nova.** No GitHub Desktop: **File → Clone repository**, aba **URL**, `flaviobeck/book-writer-skill-ptbr`, e escolha uma pasta de teste (ex.: `book-writer-skill-ptbr-test`). Pela linha de comando:
   ```
   git clone https://github.com/flaviobeck/book-writer-skill-ptbr.git book-writer-skill-ptbr-test
   ```
2. **Selecionar a `dev`** no clone de teste (`git checkout dev`).
3. **Executar a "Validação"** (seção abaixo).
4. **Se não houver correções:** apague a pasta de teste. Não é necessário criar nenhuma branch.
5. **Se houver correções:**
   1. No clone de teste, crie a branch `test-<descrição>` a partir da `dev` e publique-a.
   2. Faça as correções e os commits nessa branch, e repita a validação até passar.
   3. Abra um PR de base `dev` comparando `test-<descrição>`, com *base repository* `flaviobeck/book-writer-skill-ptbr`, e faça o merge com **Create a merge commit**.
   4. Apague a branch `test-<descrição>` (botão **Delete branch** do PR). O histórico já está na `dev`.
   5. Apague a pasta do clone de teste.
6. No clone principal, faça **Fetch** e atualize a `dev` com o que veio do PR.
 
## Primeira versão (tradução completa)
 
A primeira versão altera praticamente todos os arquivos da origem.
 
1. Traduza e adapte os arquivos na `dev`, com commits na própria `dev`.
2. Teste conforme a seção "Como testar" e leve as correções de volta para a `dev`. Repita até estar estável.
3. Leve a `dev` estável para a `release`:
   - **Se a `release` ainda não existe:** crie-a a partir da `dev`. Não há PR nesse caso, porque a `release` já nasce com o conteúdo da `dev`.
   - **Se a `release` já existe:** abra um PR de base `release` comparando `dev` e faça o merge com **Create a merge commit**, como em "Melhorias e correções".
4. Crie a tag `3.0-ptbr.1.0` na `release`: aba **Releases → Draft a new release**, em *Choose a tag* digite `3.0-ptbr.1.0`, em *Target* escolha `release`. Na descrição, escreva "Baseada na origem 3.0 (e2080f8)" e publique.
5. Em **Settings → Branches → Default branch**, troque a branch padrão para `release`.
 
## Melhorias e correções (sem mudança na origem)
 
1. Faça as alterações na `dev`.
2. Teste conforme a seção "Como testar". Toda correção feita em uma branch `test-...` precisa estar mesclada na `dev` antes do próximo passo.
3. Com a `dev` estável, abra um PR de base `release` comparando `dev` e faça o merge com **Create a merge commit**.
4. Crie a tag da nova versão na `release`, conforme o tipo de mudança:
   - **Correção:** aumente o segundo contador (ex.: de `3.0-ptbr.1.0` para `3.0-ptbr.1.1`).
   - **Melhoria:** aumente o primeiro contador e zere o segundo (ex.: de `3.0-ptbr.1.1` para `3.0-ptbr.2.0`).
 
   Na descrição, informe a versão da origem e o que mudou.
 
## Atualização quando a origem lançar uma nova versão (ex.: 3.1)
 
1. **Sincronizar a `main`.** Selecione a branch `main` e clique em **Sync fork → Update branch**. Como a `release` é a branch padrão, o botão não aparece na página inicial do repositório: troque para a `main` no seletor de branch primeiro. Depois, confirme "This branch is up to date" e copie o hash do novo último commit (ex.: `a1b2c3d`).
 
2. **Listar o que a origem mudou.** Compare a origem com ela mesma, usando a tag da última versão da origem incorporada:
   ```
   github.com/flaviobeck/book-writer-skill-ptbr/compare/origem-3.0...main
   ```
   Na aba **Files changed** estão os arquivos que a origem alterou entre a 3.0 e a 3.1. Não compare com a `release`: ela difere da origem em quase todos os arquivos por causa da tradução. Leia também o `CHANGELOG.md` da `main` para entender o que mudou.
 
3. **Mesclar a `main` na `dev`, com merge commit.** Esta é a etapa que traz a versão nova. O merge commit é o que preserva o ancestral comum com a origem; não use squash nem rebase aqui.
   - GitHub Desktop: com a `dev` selecionada, **Branch → Merge into current branch → main**.
   - Interface web: **Pull requests → New pull request**, com *base repository* `flaviobeck/book-writer-skill-ptbr`, base `dev` e compare `main`, e confirme com **Create a merge commit**.
 
   Só os arquivos que a origem alterou podem dar conflito. Os demais entram sem problema, mesmo traduzidos.
 
4. **Resolver conflitos.** Não escolha um lado automaticamente. Combine as mudanças novas da origem, que a lista do passo 2 mostra, com os nomes, campos, marcadores e comportamento deste fork. Se a origem apagou um arquivo, avalie os usos e referências antes de removê-lo.
 
5. **Revisar cada arquivo da lista**, não apenas os textos. Traduza e adapte documentação, instruções, modelos e formatos visíveis ao escritor. Se a origem alterar scripts, testes ou arquivos que criam ou leem nomes, caminhos, campos ou marcadores, revise a lógica para manter o padrão deste fork e atualize os testes correspondentes. Não traduza identificadores internos sem necessidade funcional.
 
6. **Testar.** Siga a seção "Como testar", com o clone novo, e leve as correções de volta para a `dev`.
 
7. **Publicar na `release`.** Com a `dev` estável, abra um PR de base `release` comparando `dev` e faça o merge com **Create a merge commit**. Crie a tag da nova versão com os contadores reiniciados (ex.: `3.1-ptbr.1.0`) e escreva na descrição "Baseada na origem 3.1 (a1b2c3d)".
 
8. **Marcar o novo ponto da origem.** Na `main`, crie a tag `origem-3.1` no commit `a1b2c3d` (mesmo procedimento da configuração inicial). A tag fica no final porque ela indica que a versão já foi incorporada.
 
## Validação
 
Antes de levar a `dev` para a `release`:
 
- Execute `python -m unittest tests/test_book_tools.py` e `python scripts/check_repo.py`.
- Execute também os testes de scripts no ambiente compatível disponível. Em Windows sem Bash, registre que `tests/test_scripts.sh` não foi executado e não declare essa cobertura como aprovada.
- Revise manualmente a instalação, os links, os exemplos e o comportamento dos formatos alterados.
 
## Como o merge preserva as adaptações
 
O Git compara cada arquivo com o ancestral comum das duas branches. Na primeira atualização, esse ancestral é o commit da 3.0 na `main`, de onde a `dev` nasceu. Depois que a 3.1 é mesclada na `dev`, o ancestral passa a ser a 3.1, e a próxima atualização mostra só o que for novo.
 
- **Arquivo que a origem não mudou:** a versão adaptada da `dev` permanece.
- **Arquivo de texto alterado:** integre o conteúdo novo e adapte-o ao português brasileiro e aos formatos deste fork.
- **Código ou formato alterado:** integre a lógica da origem apenas após verificar caminhos, campos, marcadores e testes usados pela versão em português.
- **Arquivo novo na origem:** avalie se é documentação, recurso ou detalhe interno; adapte-o se fizer parte da experiência do escritor.
 
## Regras
 
- Nunca edite a `main`. Ela só recebe Sync fork.
- A `main` só é mesclada na `dev`, nunca direto na `release`.
- Não use Sync fork ou Update branch em nenhuma branch além da `main`.
- Em todos os merges entre branches (`main` → `dev`, `test-...` → `dev`, `dev` → `release`), use **Create a merge commit**. Não use *Squash and merge* nem *Rebase and merge*, porque eles quebram o histórico comum e provocam conflitos repetidos nos merges seguintes.
- Nunca apague a `main`, a `dev` nem a `release`. Depois de mesclar um PR, o GitHub mostra o botão **Delete branch**: use-o apenas para branches `test-...`. Se uma branch permanente for apagada por engano, use **Restore branch** na mesma tela do PR.
- Teste sempre em um clone novo, em uma pasta nova, e apague a pasta ao final. Não teste no clone principal.
- Toda correção feita em uma branch `test-...` volta para a `dev` antes de a `dev` ir para a `release`.
- Ao abrir PRs, confira sempre o *base repository*. O GitHub, e o botão **Preview Pull Request** do GitHub Desktop, costumam propor o repositório da origem (`kshanxs`).
- Os contadores da tag da `release` só aumentam enquanto a origem não muda, e voltam para `1.0` a cada versão nova da origem.
 
## Checklist: melhorias e correções
 
- [ ] Alterações feitas e commitadas na `dev`
- [ ] Teste feito em um clone novo, com a validação executada
- [ ] Correções (se houver) mescladas na `dev` por PR da branch `test-...`; branch e pasta de teste apagadas
- [ ] PR `dev` → `release` com merge commit, sem apagar a `dev`
- [ ] Tag criada conforme o tipo de mudança (correção: `3.0-ptbr.1.1`; melhoria: `3.0-ptbr.2.0`), com a versão da origem e as mudanças na descrição
 
## Checklist: nova versão da origem
 
- [ ] Sync fork na `main`, com "up to date" confirmado
- [ ] Hash novo copiado
- [ ] Lista de arquivos obtida em `compare/origem-<anterior>...main`
- [ ] `main` mesclada na `dev` com merge commit
- [ ] Conflitos resolvidos combinando origem e adaptações do fork
- [ ] Arquivos alterados revisados; código e formatos adaptados quando necessário
- [ ] Testes Python e verificação de links executados em um clone novo
- [ ] Testes de scripts executados ou limitação do ambiente registrada
- [ ] Correções (se houver) mescladas na `dev`; branch e pasta de teste apagadas
- [ ] PR `dev` → `release` com merge commit, sem apagar a `dev`
- [ ] Tag criada com os contadores reiniciados (ex.: `3.1-ptbr.1.0`), com "Baseada na origem 3.1 (hash)" na descrição
- [ ] Tag `origem-<nova versão>` criada na `main`
 
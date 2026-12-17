# Processo de atualização de versões

Este documento descreve como trazer uma nova versão da origem (`kshanxs/book-writer-skill`) para a tradução em português (`flaviobeck/book-writer-skill-ptbr`). Ele existe apenas na branch `release`.

Todos os passos podem ser feitos pela interface web do GitHub.

## Estrutura de branches

| Branch | Função |
|---|---|
| `main` | Espelho da origem. Nunca recebe edições. É atualizada pelo botão **Sync fork**. |
| `dev-ptbr-X.Y-<hash>` | Branch de trabalho de cada versão. Nasce da `main` e recebe a tradução. |
| `release` | Versão traduzida para os usuários. Branch padrão do repositório. |

## Convenção de nomes

- **Branch de trabalho:** `dev-ptbr-<versão>-<hash>`
  - Exemplo: `dev-ptbr-3.0-e2080f8`
- **Tag na `release`:** `<versão>-<hash>`
  - Exemplo: `3.0-e2080f8`

O `<hash>` é sempre o commit da **origem**, ou seja, o último commit da `main` no momento da versão. Nunca use o hash de uma branch sua nem da `release`. Use os 7 primeiros caracteres.

O hash na tag permite saber, no futuro, até onde a origem já foi traduzida.

## Primeira versão (3.0)

1. Na `main`, confirme a mensagem "This branch is up to date with kshanxs/book-writer-skill:main".
2. Copie o hash do último commit da `main` (ex.: `e2080f8`).
3. No seletor de branch, com a `main` selecionada, crie a branch `dev-ptbr-3.0-e2080f8`.
4. Traduza os arquivos de texto (documentação, instruções, README etc.), com commit na própria `dev-ptbr-3.0-e2080f8`.
5. Com a tradução pronta, selecione a `dev-ptbr-3.0-e2080f8` e crie a branch `release` a partir dela.
6. Crie a tag na `release`: aba **Releases → Draft a new release**, em *Choose a tag* digite `3.0-e2080f8`, em *Target* escolha `release` e publique.
7. Em **Settings → Branches → Default branch**, troque a branch padrão para `release`.

Não há Pull request nesta etapa, porque a `release` já nasce com a tradução completa.

## Atualização para uma nova versão (ex.: 3.1)

1. **Sincronizar a `main`.** Selecione a branch `main` e clique em **Sync fork → Update branch**. Como a `release` é a branch padrão, o botão não aparece na página inicial do repositório: troque para a `main` no seletor de branch primeiro. Depois, confirme "This branch is up to date" e copie o hash do novo último commit (ex.: `a1b2c3d`).

2. **Listar os arquivos alterados.** Descubra o hash da tag mais recente na aba **Releases** (ex.: `3.0-e2080f8`, hash `e2080f8`) e abra:
   ```
   github.com/flaviobeck/book-writer-skill-ptbr/compare/e2080f8...main
   ```
   Na aba **Files changed** estão os arquivos que a origem alterou desde a última versão traduzida.

3. **Criar a branch de trabalho.** Com a `main` selecionada, crie `dev-ptbr-3.1-a1b2c3d`. Ela vem toda em inglês.

4. **Revisar cada arquivo da lista**, não apenas os textos. Traduza e adapte documentação, instruções, modelos e formatos visíveis ao escritor. Se a origem alterar scripts, testes ou arquivos que criam/leem nomes, caminhos, campos ou marcadores, revise a lógica para manter o padrão deste fork e atualize os testes correspondentes. Não traduza identificadores internos sem necessidade funcional. Faça as alterações na própria `dev-ptbr-3.1-a1b2c3d`.

5. **Validar antes do PR.** Execute `python -m unittest tests/test_book_tools.py` e `python scripts/check_repo.py`. Execute também os testes de scripts no ambiente compatível disponível. Em Windows sem Bash, registre que `tests/test_scripts.sh` não foi executado; não declare essa cobertura como aprovada. Revise manualmente a instalação, os links, os exemplos e o comportamento dos formatos alterados.

6. **Abrir o Pull request.** Em **Pull requests → New pull request**:
   - Em *base repository*, escolha `flaviobeck/book-writer-skill-ptbr`. O GitHub propõe por padrão o repositório da origem (`kshanxs`), e o PR não deve ir para lá.
   - Base: `release`. Compare: `dev-ptbr-3.1-a1b2c3d`.
   - Faça o merge.

7. **Resolver conflitos, se aparecerem.** Não escolha um lado automaticamente. Combine as mudanças novas da origem com os nomes, campos, marcadores e comportamento do fork. Se a origem apagou um arquivo, avalie os usos e referências antes de removê-lo da `release`.

8. **Criar a tag** `3.1-a1b2c3d` na `release`, no mesmo procedimento da primeira versão.

## Como o merge preserva adaptações existentes

O Git compara cada arquivo com o ancestral comum das duas branches, que é a versão anterior da `main` (a 3.0).

- **Arquivo que a origem não mudou:** a versão adaptada da `release` normalmente permanece.
- **Arquivo de texto alterado:** integre o conteúdo novo e adapte-o ao português brasileiro e aos formatos deste fork.
- **Código ou formato alterado:** integre a lógica upstream apenas após verificar caminhos, campos, marcadores e testes usados pela versão em português.
- **Arquivo novo na origem:** avalie se é documentação, recurso ou detalhe interno; adapte-o se fizer parte da experiência do escritor.

## Regras

- Nunca edite a `main`. Ela é só espelho.
- Nunca crie a branch de trabalho a partir da `release`. Ela nasce sempre da `main`.
- Sincronize a `main` antes de criar a branch de trabalho, para o hash no nome ser o da versão nova.
- Nunca use Sync fork ou Update branch na `release`.
- Ao abrir PRs, confira sempre o *base repository*.

## Checklist

- [ ] Sync fork na `main`, com "up to date" confirmado
- [ ] Hash novo copiado
- [ ] Lista de arquivos obtida pelo compare, usando o hash da última tag
- [ ] Branch `dev-ptbr-X.Y-<hash>` criada a partir da `main`
- [ ] Arquivos alterados revisados; código e formatos adaptados quando necessário
- [ ] Testes Python e verificação de links executados
- [ ] Testes de scripts executados ou limitação do ambiente registrada
- [ ] PR com *base repository* correto, base `release`, e merge feito
- [ ] Tag `X.Y-<hash>` criada na `release`

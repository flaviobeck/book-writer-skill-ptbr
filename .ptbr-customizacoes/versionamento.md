# Versionamento e gestão de configuração

Este guia descreve como manter o fork em português e incorporar mudanças do
repositório original.

## Branches e fluxo

| Branch | Função |
|---|---|
| `main` | Espelho da origem; recebe apenas suas atualizações. |
| `dev` | Desenvolvimento e integração das atualizações da `main`. |
| `release` | Branch padrão, usada pelos usuários; recebe a `dev` validada. |
| `test-<descrição>` | Branch opcional para testes e correções, criada a partir da `dev`. |

```text
origem → main → dev → release
                 ↕
               test
```

`main`, `dev` e `release` são permanentes. Quando uma branch de teste for
utilizada, suas correções devem voltar para a `dev` antes da publicação. Ela
pode ser apagada depois que suas alterações forem mescladas.

## Tags e versões

Tags identificam commits, não pertencem a uma branch específica:

- **Origem:** `upstream-<versão>` marca o commit da versão original
  sincronizada na `main`. A tag `upstream-3.0.0` já marca o commit `e2080f8`,
  e há uma pré-release para esse ponto. A tag, por si só, não indica que a
  versão já foi integrada à `dev`.
- **Fork:** cada versão publicada recebe uma tag no commit publicado da
  `release`. Não é necessário criar uma tag para cada commit.

O nome da versão do fork segue o formato
`<versão da origem>-ptbr.<melhorias>.<correções>`:

| Situação | Exemplo de tag do fork |
|---|---|
| Primeira versão baseada na origem 3.0.0 | `3.0.0-ptbr.1.0` |
| Primeira e segunda correções | `3.0.0-ptbr.1.1`, `3.0.0-ptbr.1.2` |
| Nova melhoria, seguida de correção | `3.0.0-ptbr.2.0`, `3.0.0-ptbr.2.1` |
| Nova versão da origem 3.1.0 integrada | `3.1.0-ptbr.1.0` |

Uma correção incrementa o último número. Uma melhoria incrementa o número
anterior e reinicia as correções em zero. Ao incorporar uma nova versão da
origem, os dois números voltam a `1.0`.

## Históricos de alterações

- O [CHANGELOG da raiz](../CHANGELOG.md) acompanha a origem; não recebe
  entradas próprias do fork.
- O [CHANGELOG do fork](CHANGELOG.md) registra suas alterações em
  **Não publicado**. Ao preparar uma versão na `dev`, organize as entradas
  sob o número e a data pretendidos, indicando a versão ou o commit da origem
  incorporado. Depois, mantenha **Não publicado** para as próximas mudanças.

## Primeira publicação

Esta é a última etapa, depois de concluir e validar a `dev`:

1. Revise as diferenças entre `dev` e `release`, inclusive o arquivo de
   manutenção que existe apenas na `release`, e resolva o que for necessário.
2. Prepare o histórico do fork para `3.0.0-ptbr.1.0` e confirme que todas as
   alterações e correções estão na `dev`.
3. Abra um PR no repositório do fork, com base `release` e comparação `dev`.
   Revise o resultado e faça o merge com **Create a merge commit**.
4. No GitHub, crie a release `3.0.0-ptbr.1.0`, com a tag apontando para o
   commit publicado na `release`. Informe que ela é baseada na origem 3.0.0
   (`e2080f8`) e publique-a como **Latest release**, não como pré-release.

## Correções e melhorias do fork

1. Faça a alteração na `dev` e registre-a no histórico do fork.
2. Execute a [validação](#validação). Se usar uma branch de teste, mescle as
   correções de volta para a `dev` e valide novamente.
3. Prepare o histórico com o número da versão e a base da origem.
4. Abra um PR de `dev` para `release`, revise e faça o merge com
   **Create a merge commit**.
5. Crie uma tag para o commit publicado e publique a versão como **Latest
   release**, com as alterações e a base da origem na descrição.

## Atualização da origem

1. Sincronize a `main` com o repositório original, sem editar a `main`.
2. Identifique no histórico do fork o último commit da origem incorporado à
   `dev` e compare-o com a `main` atual. Por exemplo, se a última base
   incorporada for `upstream-3.0.0`, use
   `git diff --name-status upstream-3.0.0 main`. Consulte também o
   `CHANGELOG.md` da origem.
3. Se a atualização corresponder a uma nova versão da origem, crie a tag
   `upstream-<versão>` no commit sincronizado da `main`. Não mova uma tag
   existente; se necessário, registre o hash exato do commit. Essa marcação
   não substitui a integração na `dev`.
4. Integre a `main` à `dev` por PR ou merge, preservando o histórico com um
   merge commit. Revise os conflitos e os arquivos alterados, inclusive
   scripts, testes, nomes e formatos; combine as novidades da origem com as
   adaptações do fork.
5. Registre a nova base e as alterações no histórico do fork. Teste e publique
   seguindo [Correções e melhorias do fork](#correções-e-melhorias-do-fork),
   usando a versão da origem incorporada na nova tag do fork.

## Validação

Antes de publicar:

- Execute `python -m unittest discover -s tests -p "test_*.py"` e
  `python scripts/check_repo.py`.
- Execute `tests/test_scripts.sh` em ambiente compatível; se não for possível,
  registre a limitação e não declare essa cobertura como aprovada.
- Revise instalação, links, exemplos e comportamentos afetados.

Os testes podem ser executados no ambiente adequado disponível; não é
obrigatório criar um clone novo para cada validação.

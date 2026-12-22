# Produção

Ferramentas para transformar os capítulos em um manuscrito completo.

## Uso

Peça ao assistente para verificar ou exportar o livro, ou execute o comando pela raiz do projeto:

```text
python3 Memoria_do_Livro/Producao/Scripts/book.py check
python3 Memoria_do_Livro/Producao/Scripts/book.py export all
```

No Windows, use `python` ou `py` em vez de `python3`.

| Comando | Função |
|---|---|
| `doctor` | Mostra ferramentas instaladas e opcionais ausentes |
| `check` | Executa auditoria, continuidade e pesquisa pendente |
| `audit 3` | Examina padrões no capítulo 3 |
| `voice minha_escrita.md` | Aprende padrões da amostra do autor |
| `continuity` | Compara os capítulos com `Essencial/registro_de_continuidade.md` |
| `lint` | Executa Vale e Harper quando disponíveis |
| `export docx`, `epub` ou `all` | Compila o livro; use `--draft` para permitir pesquisa pendente |

As verificações não alteram os capítulos. Para ignorar uma regra específica, adicione seu identificador a `Estilo/ignorar_na_auditoria.txt`.

**Limitações:** a auditoria, o perfil de voz e as regras incluídas do Vale
procuram apenas alguns padrões em português. Seus resultados são sugestões,
não correções gramaticais nem provas de autoria por IA; avalie-os em contexto.
O Harper pode não oferecer suporte adequado ao português. A continuidade
compara algumas cores de olhos e cabelos no singular e no plural quando o
personagem e o atributo aparecem na mesma frase. Também sugere possíveis
grafias incorretas de nomes, inclusive com acentos. Essas verificações são
limitadas e exigem revisão humana. Se nenhum capítulo for reconhecido, a
verificação de continuidade é interrompida e informa que não foi realizada.

O perfil de voz usa somente amostras escritas pelo autor e não representa
sua voz por completo. Perfis criados pela versão anterior precisam ser
refeitos com `voice minha_escrita.md` antes de executar `audit` ou `check`.

Python 3.8 ou superior é suficiente para as verificações. A exportação requer [Pandoc](https://pandoc.org/installing.html). Vale, Harper e EPUBCheck são opcionais.

Para uma capa de EPUB, salve `capa.jpg`, `capa.jpeg` ou `capa.png` em `Manuscrito/`.

## Nomes dos capítulos

| Arquivo | Posição |
|---|---|
| `Prologo.md` | Primeiro |
| `Capitulo01.md`, `Capitulo02.md`, ... | Em ordem numérica |
| `Interludio02.md` | Depois do capítulo 2 |
| `Epilogo.md` | Último |

Cópias como `Capitulo01_antigo.md` ou `Capitulo01_rascunho.md` são ignoradas. Duplicatas de número interrompem a montagem.
Nomes em inglês, como `Chapter01.md`, não são reconhecidos e são informados como arquivos ignorados.

Arquivos opcionais `Elementos_Iniciais.md` e `Elementos_Finais.md` podem ser colocados na raiz do projeto.

## Compilar capítulos

Cria `Manuscrito/LIVRO_COMPILADO.md`.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File Memoria_do_Livro\Producao\Scripts\combine_chapters.ps1
```

Com `-Strict`, marcadores `[PESQUISA NECESSARIA: descrição]` impedem a montagem final.

## Criar arquivo Word

Requer Pandoc. Cria `Manuscrito/LIVRO.docx`.

```powershell
Memoria_do_Livro\Producao\Scripts\generate_docx.bat --no-open
```

| Opção | Efeito |
|---|---|
| `--draft` | Permite pesquisa pendente e cria `LIVRO_RASCUNHO.docx` |
| `--no-open` | Não abre o arquivo concluído |

## Estilo do Word

O Pandoc usa `Scripts/reference.docx` quando disponível. O modelo é criado no Windows pelo script `prepare_word_template.ps1`. Use `-Force` para recriá-lo.

## Capas

Consulte `Geracao_de_Imagens/instrucoes_de_capa.md` para prompts e especificações.

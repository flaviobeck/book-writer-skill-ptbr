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

As verificações não alteram os capítulos. Para ignorar um padrão ou nome específico, adicione-o a `Estilo/ignorar_na_auditoria.txt`.

**Limitação em português:** a auditoria de prosa, o perfil de voz e as regras do Vale não substituem uma revisão completa em português brasileiro. O Harper e o Vale podem não oferecer suporte adequado ao português. O registro de continuidade também depende de contexto e pode exigir revisão humana.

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

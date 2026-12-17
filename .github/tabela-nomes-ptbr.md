# Proposta de nomes e formatos em português

## Situação

Esta tabela apoia a etapa 1 do [plano do projeto](plano-projeto.md). Os nomes
em português abaixo são **propostas para revisão**, não funcionalidades já
implementadas. O marcador de pesquisa e a possibilidade de manter nomes e
comandos internos em inglês estão definidos na
[ADR 0001](adr/0001-experiencia-em-portugues-brasileiro.md).

Os caminhos da coluna “atual” descrevem a versão existente da skill. As
propostas referem-se à documentação do repositório ou a projetos de livros
novos, conforme indicado em cada seção. Não está prevista compatibilidade com
projetos da versão original.

Como convenção inicial para discussão, os nomes de arquivos e pastas do livro
são propostos sem acentos e sem espaços. Textos apresentados ao escritor,
incluindo títulos e mensagens, devem usar acentuação normal. Os nomes de scripts,
comandos e argumentos internos não precisam ser traduzidos: o agente interpreta
os pedidos do escritor e executa as ferramentas.

## Arquivos envolvidos

As siglas abaixo identificam os principais pontos de criação, leitura ou
documentação de cada nome. Devem ser verificadas também as demais referências
encontradas durante a implementação.

| Sigla | Arquivos ou área |
|---|---|
| **A** | [Instruções da skill](../book-writer/SKILL.md) |
| **B** | [Ferramenta principal do livro](../book-writer/assets/book-memory-bank/Production/Scripts/book.py) |
| **C** | Scripts de compilação: [PowerShell](../book-writer/assets/book-memory-bank/Production/Scripts/combine_chapters.ps1) e [shell](../book-writer/assets/book-memory-bank/Production/Scripts/combine_chapters.sh) |
| **E** | Exportação: [Windows](../book-writer/assets/book-memory-bank/Production/Scripts/generate_docx.bat), [shell](../book-writer/assets/book-memory-bank/Production/Scripts/generate_docx.sh), [modelo Word](../book-writer/assets/book-memory-bank/Production/Scripts/prepare_word_template.ps1) e **B** |
| **M** | [Banco de memória e modelos](../book-writer/assets/book-memory-bank) |
| **R** | [Referências do agente](../book-writer/references) |
| **D** | [README](../README.md), [documentação de uso](../docs) e guias em **M** |
| **T** | [Testes](../tests) e [verificação do repositório](../scripts/check_repo.py) |

## Documentação da skill neste repositório

Estes arquivos explicam a instalação e os recursos da skill; não são arquivos
gerados para o livro do escritor. Os nomes abaixo são propostas para revisão.

| Atual | Proposta | Função e ajustes |
|---|---|---|
| [README.md](../README.md) | Manter o nome; traduzir e adaptar o conteúdo. | Apresentação e instalação da skill. O nome atual é reconhecido pelo GitHub; atualizar os links e a instalação do fork. |
| [docs/USAGE.md](../docs/USAGE.md) | `docs/GUIA_DE_USO.md` | Traduzir o guia de uso e atualizar os links no [README do repositório](../README.md) e as referências na documentação. |
| [docs/FEATURES.md](../docs/FEATURES.md) | `docs/RECURSOS.md` | Traduzir a descrição dos recursos e atualizar os links no [README do repositório](../README.md) e a estrutura de arquivos descrita no próprio documento. |

### Guias copiados para o projeto do livro

| Arquivo atual no repositório | Caminho proposto no projeto do livro | Tratamento |
|---|---|---|
| [Banco de memória: README.md](../book-writer/assets/book-memory-bank/README.md) | `Memoria_do_Livro/LEIA-ME.md` | Traduzir a explicação da memória e sua estrutura. |
| [Produção: README.md](../book-writer/assets/book-memory-bank/Production/README.md) | `Memoria_do_Livro/Producao/LEIA-ME.md` | Traduzir os recursos de produção e ajustar caminhos e exemplos. |
| [Modelos: README.md](../book-writer/assets/book-memory-bank/Core/Templates/README.md) | `Memoria_do_Livro/Essencial/Modelos/LEIA-ME.md` | Traduzir a relação de modelos e seus destinos. |

### Instruções e referências internas da skill

O conteúdo destes arquivos precisa ser adaptado porque orienta o agente e
pode influenciar conversas e livros. **Não é necessário renomear seus
arquivos internos apenas para traduzi-los**; os nomes técnicos abaixo são
mantidos como proposta, sujeitos à verificação de referências e compatibilidade
com o mecanismo de skills.

| Arquivo atual | Tratamento |
|---|---|
| [SKILL.md](../book-writer/SKILL.md) | Manter o nome de entrada da skill; adaptar instruções, acionamento por pedidos em português e fluxos. |
| [author_rules.md](../book-writer/references/author_rules.md) | Adaptar regras de autoria, gramática, pontuação e exemplos culturais. |
| [book_memory_protocol.md](../book-writer/references/book_memory_protocol.md) | Adaptar atualização e leitura da memória, caminhos e relatórios. |
| [chapter_craft.md](../book-writer/references/chapter_craft.md) | Adaptar instruções e exemplos de construção de capítulos. |
| [chapter_titles_guide.md](../book-writer/references/chapter_titles_guide.md) | Adaptar a geração e o destino do guia de títulos. |
| [character_worldbuilding_tables.md](../book-writer/references/character_worldbuilding_tables.md) | Adaptar perfis, tabelas, exemplos e caminhos do livro. |
| [childrens_book_craft.md](../book-writer/references/childrens_book_craft.md) | Adaptar alfabetização, rimas, ritmo e exemplos infantis ao português brasileiro. |
| [cold_reader.md](../book-writer/references/cold_reader.md) | Adaptar a leitura crítica e o local dos relatórios. |
| [humanizing_prose.md](../book-writer/references/humanizing_prose.md) | Adaptar orientações de estilo, travessões e limites da auditoria. |
| [memory_update_prompts.md](../book-writer/references/memory_update_prompts.md) | Adaptar instruções e caminhos de atualização da memória. |
| [opening_chapter_checklist.md](../book-writer/references/opening_chapter_checklist.md) | Adaptar a lista de revisão do capítulo inicial. |
| [parallel_workflows.md](../book-writer/references/parallel_workflows.md) | Adaptar instruções e caminhos de planejamento e revisão em paralelo. |
| [popscience_history_rules.md](../book-writer/references/popscience_history_rules.md) | Adaptar orientações de não ficção e marcadores de pesquisa. |
| [punctuation_guide.md](../book-writer/references/punctuation_guide.md) | Adaptar pontuação e exemplos, inclusive falas com travessão. |
| [query_letter_guide.md](../book-writer/references/query_letter_guide.md) | Adaptar materiais de apresentação e considerar o mercado editorial brasileiro. |
| [readme_template.md](../book-writer/references/readme_template.md) | Adaptar o conteúdo e os caminhos da apresentação gerada para o livro. |
| [revision_checklist.md](../book-writer/references/revision_checklist.md) | Adaptar critérios de revisão e pontuação. |
| [spinoff_guide.md](../book-writer/references/spinoff_guide.md) | Adaptar a criação de obras derivadas, caminhos e marcadores. |
| [story_forge.md](../book-writer/references/story_forge.md) | Adaptar a conversa inicial, o idioma padrão e os exemplos. |

### Arquivos preservados ou de apoio ao desenvolvimento

| Arquivo ou grupo | Tratamento |
|---|---|
| [LICENSE](../LICENSE) e [THIRD_PARTY_NOTICES.md](../book-writer/THIRD_PARTY_NOTICES.md) | Preservar licença e créditos; não renomear ou reescrever como parte da tradução. |
| [CHANGELOG.md](../CHANGELOG.md) | Preservar o histórico original; registrar as mudanças do fork em novas entradas quando necessário. |
| [.gitattributes](../.gitattributes) | Manter a configuração técnica de finais de linha. |
| [check_repo.py](../scripts/check_repo.py) | Manter nome interno; adaptar verificações de links, nomes e cabeçalhos quando os formatos mudarem. |
| [test_book_tools.py](../tests/test_book_tools.py) e [test_scripts.sh](../tests/test_scripts.sh) | Manter nomes internos; adaptar e acrescentar testes para o comportamento em português. |
| [Howto_Update_Versions.md](Howto_Update_Versions.md) | Manter como apoio ao desenvolvimento e revisar o processo de incorporação de mudanças da origem. |
| [ADR 0001](adr/0001-experiencia-em-portugues-brasileiro.md), [plano](plano-projeto.md) e [tabela-nomes-ptbr.md](tabela-nomes-ptbr.md) | Manter na pasta de apoio `.github` e atualizá-los quando necessário. |

## Pastas do projeto do livro

| Atual | Proposta | Função | Envolvidos |
|---|---|---|---|
| `Chapters/` | `Capitulos/` | Capítulos e outras partes do livro. | A, B, C, R, D, T |
| `Outlines/` | `Planejamento/` | Planejamento geral e de capítulos. | A, M, R, D |
| `Outlines/Chapter_Outlines/` | `Planejamento/Capitulos/` | Planejamento de cada capítulo. | A, M, R, D |
| `Outlines/Scene_Cards/` | `Planejamento/Fichas_de_Cena/` | Fichas opcionais de cena. | M, R, D |
| `Research/` | `Pesquisa/` | Pesquisa e relatórios. | A, B, M, R, D |
| `Research/cold_reads/` | `Pesquisa/Leituras_Criticas/` | Relatórios de leitura sem conhecimento prévio do plano. | R |
| `Revisions/` | `Revisoes/` | Cópias dos capítulos antes de revisões. | A, R, D |
| `Manuscript/` | `Manuscrito/` | Livro compilado e exportações. | A, B, C, E, R, D, T |
| `book-memory-bank/` | `Memoria_do_Livro/` | Memória persistente e ferramentas do livro. | A, B, M, R, D, T |
| `book-memory-bank/Core/` | `Memoria_do_Livro/Essencial/` | Informações centrais do livro. | A, B, M, R, D, T |
| `book-memory-bank/Core/Templates/` | `Memoria_do_Livro/Essencial/Modelos/` | Modelos de planejamento e acompanhamento. | A, M, R, D |
| `book-memory-bank/Style/` | `Memoria_do_Livro/Estilo/` | Estilo do autor e configuração da auditoria. | A, B, M, R, D |
| `book-memory-bank/Production/` | `Memoria_do_Livro/Producao/` | Ferramentas de produção. | A, B, M, R, D, T |
| `book-memory-bank/Production/Scripts/` | `Memoria_do_Livro/Producao/Scripts/` | Scripts internos de verificação e exportação. | A, B, C, E, M, D, T |
| `book-memory-bank/Production/AI_Generation/` | `Memoria_do_Livro/Producao/Geracao_de_Imagens/` | Orientações para criação de capas. | M, D |
| `book-memory-bank/Production/Vale/` | `Memoria_do_Livro/Producao/Vale/` | Configuração opcional da ferramenta Vale. | B, M, D |

As pastas acima não são todas criadas de imediato: algumas são opcionais ou
aparecem somente quando o recurso correspondente é usado.

## Capítulos e montagem

| Atual | Proposta | Função ou regra | Envolvidos |
|---|---|---|---|
| `Chapters/Prologue.md` | `Capitulos/Prologo.md` | Primeira parte opcional. | A, B, C, R, D, T |
| `Chapters/Chapter01.md` | `Capitulos/Capitulo01.md` | Capítulo numerado; o número determina a ordem. | A, B, C, R, D, T |
| `Chapters/Interlude02.md` | `Capitulos/Interludio02.md` | Parte opcional após o capítulo de mesmo número. | A, B, C, R, D, T |
| `Chapters/Epilogue.md` | `Capitulos/Epilogo.md` | Última parte opcional. | A, B, C, R, D, T |
| `Front_Matter.md` | `Elementos_Iniciais.md` | Conteúdo opcional antes dos capítulos. | C, D, T |
| `Back_Matter.md` | `Elementos_Finais.md` | Conteúdo opcional após os capítulos. | C, D, T |
| `Manuscript/COMBINED.md` | `Manuscrito/LIVRO_COMPILADO.md` | Manuscrito combinado em Markdown. | B, C, E, M, R, D, T |
| `Manuscript/BOOK.docx`, `BOOK.epub` | `Manuscrito/LIVRO.docx`, `LIVRO.epub` | Exportações finais. | B, E, M, D, T |
| `Manuscript/BOOK_DRAFT.docx`, `BOOK_DRAFT.epub` | `Manuscrito/LIVRO_RASCUNHO.docx`, `LIVRO_RASCUNHO.epub` | Exportações para revisão com pesquisa pendente. | B, E, M, D, T |
| `Manuscript/cover.jpg`, `cover.jpeg`, `cover.png` | `Manuscrito/capa.jpg`, `capa.jpeg`, `capa.png` | Imagem de capa opcional do EPUB. | B, M, D |
| `Chapter01_old.md`, `Chapter01_draft.md` e outros sufixos reconhecidos | `Capitulo01_antigo.md`, `Capitulo01_rascunho.md` e equivalentes em português | Cópias excluídas da montagem; definir e testar a lista completa de sufixos. | B, C, D, T |

Além dos nomes acima, a implementação deve definir formatos de referência a
capítulos, como `Cap 3` ou `Capitulo 3`, e manter a detecção de duplicatas e a
ordem de leitura coerentes em **B** e **C**.

## Planejamento, pesquisa e apresentação

| Atual | Proposta | Função | Envolvidos |
|---|---|---|---|
| `Outlines/Master_Outline.md` | `Planejamento/Plano_Geral.md` | Estrutura geral do livro. | A, M, R, D |
| `Outlines/Chapter_Outlines/Chapter01_Outline.md` | `Planejamento/Capitulos/Capitulo01_Plano.md` | Plano de um capítulo. | A, M, R, D |
| `Outlines/chapter-titles-guide.md` | `Planejamento/guia_de_titulos.md` | Guia de títulos de capítulos. | A, M, R, D |
| `Outlines/Synopsis.md` | `Planejamento/Sinopse.md` | Sinopse opcional. | R |
| `Outlines/Timeline.md` | `Planejamento/Linha_do_Tempo.md` | Cronologia opcional. | R |
| `Research/research_tracker.md` | `Pesquisa/controle_de_pesquisa.md` | Registro de pesquisa pendente e resolvida. | A, M, R, D |
| `Research/beta_reader_log.md` | `Pesquisa/registro_de_leitores_beta.md` | Registro de comentários de leitores. | M, R, D |
| `Research/continuity_diagnostic_report.md` | `Pesquisa/relatorio_de_continuidade.md` | Relatório de continuidade. | A, R, D |
| `Research/prose_audit.md` | `Pesquisa/auditoria_de_prosa.md` | Relatório salvo da auditoria. | B, R |
| `README.md` do projeto do livro | `LEIA-ME.md` | Apresentação gerada para o livro. | A, R, D |
| `BOOK_README.md` | `LEIA-ME_DO_LIVRO.md` | Alternativa quando a apresentação principal já existir e o autor não quiser substituí-la. | A, R |

Ambos os nomes propostos se referem à apresentação do **livro do escritor**,
não ao README deste repositório. A proposta ainda precisa de aprovação e exige
revisar as instruções de substituição, os links gerados e a apresentação
automática em plataformas como o GitHub.

## Arquivos da memória do livro

Os nomes abaixo são relativos a `Memoria_do_Livro/Essencial/`, exceto quando
outra pasta for indicada.

| Atual | Proposta | Função | Envolvidos |
|---|---|---|---|
| `projectbrief.md` | `resumo_do_projeto.md` | Dados e objetivos do livro. | A, B, M, R, D, T |
| `activeContext.md` | `contexto_atual.md` | Estado atual e índice da memória. | A, M, R, D, T |
| `continuity_ledger.md` | `registro_de_continuidade.md` | Dados verificáveis de continuidade. | A, B, M, R, D, T |
| `progress.md` | `progresso.md` | Acompanhamento do livro. | A, M, R, D |
| `story_structure.md` | `estrutura_da_historia.md` | Estrutura, temas e arcos. | A, M, R, D |
| `world_and_characters.md` | `mundo_e_personagens.md` | Personagens, relações e cenário. | A, M, R, D, T |
| `pacing_blueprint.md` | `planejamento_de_ritmo.md` | Planejamento opcional de ritmo. | A, M, R, D |
| `character_arcs.md` | `arcos_dos_personagens.md` | Acompanhamento opcional dos arcos. | A, M, R |
| `themes_and_motifs.md` | `temas_e_motivos.md` | Acompanhamento opcional de temas e motivos. | A, M, R |
| `world_gita.md`, `tech_gita.md`, `lore_gita.md` | `guia_do_mundo.md`, `guia_de_tecnologia.md`, `guia_de_conhecimento.md` | Referências opcionais do universo. | A, M, R |
| `Style/style_guide.md` | `Estilo/guia_de_estilo.md` | Preferências de estilo do autor. | A, M, R, D |
| `Style/audit_ignore.txt` | `Estilo/ignorar_na_auditoria.txt` | Regras ou nomes a ignorar na auditoria. | B, M, D, T |
| `Style/voice_baseline.json` | `Estilo/perfil_de_voz.json` | Medidas da amostra de escrita do autor. | B, D, T |
| `Production/AI_Generation/cover_prompts.md` | `Producao/Geracao_de_Imagens/instrucoes_de_capa.md` | Orientações para geração de capa. | M, D |

## Modelos copiados com a memória

Os nomes atuais são relativos a `Core/Templates/`; os propostos, a
`Essencial/Modelos/`. A criação e o uso estão em **A**, **M**, **R** e **D**;
o modelo de pesquisa também é copiado durante a inicialização.

| Atual | Proposta |
|---|---|
| `master_outline_template.md` | `modelo_plano_geral.md` |
| `chapter_outline_template.md` | `modelo_plano_de_capitulo.md` |
| `chapter_titles_guide_template.md` | `modelo_guia_de_titulos.md` |
| `scene_card_template.md` | `modelo_ficha_de_cena.md` |
| `pacing_blueprint_template.md` | `modelo_planejamento_de_ritmo.md` |
| `character_arcs_template.md` | `modelo_arcos_dos_personagens.md` |
| `themes_and_motifs_template.md` | `modelo_temas_e_motivos.md` |
| `world_gita_template.md` | `modelo_guia_do_mundo.md` |
| `research_tracker_template.md` | `modelo_controle_de_pesquisa.md` |
| `beta_reader_log_template.md` | `modelo_registro_de_leitores_beta.md` |
| `README.md` | `LEIA-ME.md` |

Os guias `README.md` copiados nas demais pastas da memória também deverão ter
seus nomes e referências revisados conforme a convenção aprovada.

## Ferramentas copiadas para o projeto

Os nomes dos scripts e arquivos internos de configuração podem ser mantidos em
inglês. Os caminhos propostos são relativos a `Memoria_do_Livro/Producao/`;
a pasta principal da memória e sua pasta de produção continuam sendo propostas
para revisão.

| Atual | Proposta | Envolvidos |
|---|---|---|
| `Scripts/book.py` | `Scripts/book.py` | A, B, M, R, D, T |
| `Scripts/combine_chapters.ps1`, `Scripts/combine_chapters.sh` | Manter os nomes atuais. | B, C, E, M, D, T |
| `Scripts/generate_docx.bat`, `Scripts/generate_docx.sh` | Manter os nomes atuais. | B, E, M, D, T |
| `Scripts/prepare_word_template.ps1`, `Scripts/page_breaks.lua`, `Scripts/reference.docx` | Manter os nomes atuais. | B, E, M, D, T |
| `Vale/vale.ini`, `Vale/styles/BookWriter/AIWords.yml`, `EmDash.yml`, `StockPhrases.yml` | Manter os nomes internos; adaptar a configuração e as regras quando necessário. | B, M |

## Campos e marcadores interpretados

As traduções dos campos abaixo exigem mudanças coordenadas: não são apenas
rótulos decorativos.

| Atual | Proposta | Uso e envolvidos |
|---|---|---|
| `**Title**`, `**Author**`, `**Language**` em `projectbrief.md` | `**Título**`, `**Autor**`, `**Idioma**` | **B** lê esses campos para metadados do EPUB; alinhar **M**, **A**, **R** e **T**. |
| Idioma ausente: `en` | Idioma ausente: `pt-BR` | Padrão proposto para EPUB; manter o idioma explicitamente escolhido pelo autor. **B**, **M**, **R**, **D**, **T**. |
| `## Memory Status & File Index` | `## Estado da memória e índice de arquivos` | O agente usa o índice e **T** verifica o título; alinhar **M**, **A** e **R**. |
| Seção `Characters`: `Name`, `Aliases`, `Dies In`, `Notes` | `Personagens`: `Nome`, `Apelidos`, `Morre no capítulo`, `Observações` | Registro de continuidade; **B** lê seções e colunas literalmente. Alinhar **M**, **A**, **R** e **T**. |
| Seção `Promises`: `Promise`, `Keywords`, `Planted In`, `Pays Off In`, `Notes` | `Promessas`: `Promessa`, `Palavras-chave`, `Introduzida no capítulo`, `Resolvida no capítulo`, `Observações` | Verificação de introdução e resolução; **B**, **M**, **A**, **R**, **T**. |
| Seção `Secrets`: `Secret`, `Keywords`, `Character`, `Learns In` | `Segredos`: `Segredo`, `Palavras-chave`, `Personagem`, `Descobre no capítulo` | Verificação de conhecimento antecipado; **B**, **M**, **A**, **R**, **T**. |
| Seção `Facts`: `Subject`, `Attribute`, `Value`, `Since` | `Fatos`: `Sujeito`, `Atributo`, `Valor`, `Desde o capítulo` | Verificação de fatos e cronologia; **B**, **M**, **A**, **R**, **T**. |
| Valores de atributos e cores em inglês, como `eyes`, `hair` e `green` | Valores em português, como `olhos`, `cabelo` e `verde` | A detecção atual depende de palavras inglesas; adaptar também reconhecimento de acentos e variações. **B**, **M**, **T**. |
| `[NEED RESEARCH: descrição]` | `[PESQUISA NECESSARIA: descrição]` | Marcador **já decidido**; **B** e **C** o verificam, inclusive no bloqueio da exportação final. Alinhar **A**, **M**, **R**, **D**, **E** e **T**. |
| `[FICTION]` | `[FICCAO]` | Marcação de elementos fictícios; proposta a alinhar em **A**, **M**, **R** e **D**. |
| `[SPINOFF ADDITION]` | `[ADICAO A OBRA DERIVADA]` | Marcação de adições a uma obra derivada; proposta a alinhar em **R**. |
| `{{TOKEN:...}}` e demais campos entre chaves dos modelos | Traduzir descrições destinadas ao escritor; identificadores internos podem ser mantidos. | Revisar preenchimento e remoção em **A**, **M** e **R**. |

Os nomes de colunas devem ser testados como parte do formato completo das
tabelas, incluindo referências a capítulos e valores vazios ou pendentes.

## Pedidos ao agente e comandos internos

O escritor faz pedidos em português; o agente escolhe e executa os comandos
internos necessários. Não é preciso renomear os comandos ou argumentos apenas
para traduzi-los. Os exemplos abaixo ilustram o comportamento desejado, ainda
não implementado.

| Pedido do escritor | Exemplo de comando interno | Função |
|---|---|---|
| Verificar o livro | `book.py check` | Verificar prosa, continuidade e pesquisa. |
| Auditar o capítulo 3 | `book.py audit 3` | Examinar padrões de prosa. |
| Aprender minha voz | `book.py voice amostra.md` | Registrar medidas de uma amostra do autor. |
| Verificar continuidade | `book.py continuity` | Verificar o registro de continuidade. |
| Exportar todos os formatos | `book.py export all` | Gerar o livro. |
| Exportar um rascunho | `book.py export all --draft` | Permitir pesquisa pendente em uma cópia de revisão. |

Comandos como `doctor` e `lint`, e opções como `--save`, `--strict`,
`--no-open` e `-Force`, também podem manter os nomes atuais. Resultados e
relatórios apresentados ao escritor devem ser compreensíveis em português;
isso pode ser feito pelo agente ou pela própria ferramenta. Identificadores
internos não precisam ser traduzidos, mas itens que o escritor deva preencher
ou interpretar precisam ser tratados na experiência em português.

## Critérios para aprovação e implementação

1. Revisar as propostas com o responsável pelo projeto, inclusive a convenção
   de acentos e os nomes de arquivos e pastas do livro.
2. Atualizar criação, leitura, referências, documentação e testes de cada
   formato em conjunto; não manter nomes antigos por compatibilidade.
3. Testar capítulos fora de ordem, duplicatas, cópias antigas, pesquisa
   pendente, rascunho, exportação e metadados do EPUB.
4. Testar os campos traduzidos do registro de continuidade com dados em
   português e preservar os arquivos do autor em caso de falha.

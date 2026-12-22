# Modelo de apresentação do livro

Este modelo serve para gerar `LEIA-ME.md` na raiz do projeto do livro após a inicialização.

**Instructions for the AI:**
1. Read all `{{TOKEN}}` placeholders below
2. Fill each one using answers from the Story Forge and the newly created memory bank files
3. Delete any section whose data is entirely "a definir" (except the Progresso and Situação sections — always include those)
4. If GitHub visibility is `none`, remove the badges block entirely
5. If GitHub visibility is `private`, keep badges but use `#` as the URL and add the note below the badges
6. Salve o resultado como `LEIA-ME.md` na raiz do projeto. Se já existir, pergunte antes de substituir; se o autor não quiser, use `LEIA-ME_DO_LIVRO.md`.
7. Não peça que o autor revise o arquivo, a menos que ele solicite. O documento pode ser editado a qualquer momento.

---

<!-- ============================================================ -->
<!-- INÍCIO DO MODELO — o conteúdo abaixo será salvo em LEIA-ME.md -->
<!-- ============================================================ -->

<div align="center">

# {{BOOK_EMOJI}} {{BOOK_TITLE}}

*{{BOOK_TAGLINE}}*

<!-- BADGES: fill REPO_URL if public; use # if private; remove block entirely if no GitHub -->
[![Situação](https://img.shields.io/badge/situa%C3%A7%C3%A3o-em%20andamento-orange?style=flat-square)]({{REPO_URL}})
[![Capítulos](https://img.shields.io/badge/cap%C3%ADtulos-{{CHAPTER_COUNT}}%20escritos-blue?style=flat-square)]({{REPO_URL}}/{{CHAPTERS_DIR}})
[![Gênero](https://img.shields.io/badge/g%C3%AAnero-{{GENRE_BADGE}}-purple?style=flat-square)]({{REPO_URL}})

</div>

<!-- PRIVATE REPO NOTE: add this line below badges if visibility = private -->
<!-- > *Este repositório é privado. Atualize os links dos indicadores se ele se tornar público.* -->

---

## Sobre o livro

**{{BOOK_TITLE}}** {{PREMISE_PARAGRAPH}}

<!-- If writing in a historical genre, add this block: -->
<!-- > *Esta é uma obra de história narrativa. Datas, acontecimentos e fatos biográficos se baseiam em registros históricos. Elementos fictícios são identificados.* -->

> *"{{OPENING_QUOTE}}"*

<!-- Remove the quote block if no quote was provided -->

---

## Escopo{{SCOPE_SUBTITLE}}

{{SCOPE_DESCRIPTION}}

| Período | Arco | Capítulos |
|---|---|---|
{{SCOPE_TABLE_ROWS}}

<!-- SCOPE_TABLE_ROWS format (one row per arc):
| {{TIME_PERIOD}} | **{{ARC_NAME}}** — {{ARC_DESCRIPTION}} | {{CHAPTER_RANGE}} |
Remove this table entirely if scope is "a definir" -->

---

## Estrutura do projeto

```
{{PROJECT_ROOT_NAME}}/
├── Capitulos/ # Capítulos do livro
├── Ilustracoes/ # Ilustrações dos capítulos
├── Planejamento/
│ ├── Plano_Geral.md # Estrutura da história
│ └── Capitulos/ # Planos dos capítulos
├── Pesquisa/ # Controle de pesquisa e relatórios de continuidade
├── Revisoes/ # Cópias anteriores às revisões
├── Manuscrito/ # Livro compilado
├── Memoria_do_Livro/ # Memória do livro
│ ├── Essencial/ # Resumo do projeto, estrutura, personagens e progresso
│ └── Estilo/ # Guia de estilo e convenções de voz
└── LEIA-ME.md # Apresentação deste livro
```

---

## Personagens centrais

| Personagem | Papel |
|---|---|
{{FIGURES_TABLE_ROWS}}

<!-- FIGURES_TABLE_ROWS format:
| **{{CHARACTER_NAME}}** {{LIFE_DATES}} | {{CHARACTER_ROLE}} |
Include protagonist, antagonist, and any key supporting figures gathered in the Forge -->
<!-- Remove this section if no characters were defined -->

---

## Acontecimentos importantes{{KEY_EVENTS_SUBTITLE}}

{{KEY_EVENTS_LIST}}

<!-- KEY_EVENTS_LIST format:
- **{{LOCATION}}, {{YEAR}}** — {{EVENT_DESCRIPTION}}
Remove this section if no key events were defined -->

---

## Abordagem de escrita

{{WRITING_APPROACH_PARAGRAPH}}

<!-- If a style reference was given:
The prose aims for the register of **{{STYLE_REFERENCE}}** — {{STYLE_DESCRIPTION}}.
If historical genre: Historical claims are hedged where evidence is uncertain. [FICCAO] elements are marked in the memory bank. -->

---

## Progresso

| Item | Situação |
|---|---|
{{PROGRESS_TABLE_ROWS}}

<!-- PROGRESS_TABLE_ROWS: generate one row per chapter/component.
Start with all chapters as Não iniciado. AI updates this table on each chapter write.
Format:
| {{CHAPTER_NAME}} | {{STATUS_EMOJI}} {{STATUS_TEXT}} |
Status options: ✅ Concluído / ✏️ Rascunho / ⬜ Não iniciado -->

---

{{SOURCES_SECTION}}

<!-- SOURCES_SECTION: include only if user provided sources during the Forge.
Format:
## Fontes

**Primárias:**
- {{SOURCE_1}}

**Secundárias:**
- {{SOURCE_2}}

Remove entire section if no sources were given -->

---

## Situação

Este livro está em desenvolvimento. Os capítulos são adicionados e revisados
conforme o projeto avança.

*Início: {{START_DATE}}*

<!-- ============================================================ -->
<!-- END README TEMPLATE -->
<!-- ============================================================ -->

---

## Token Reference

| Token | Source |
|---|---|
| `{{BOOK_EMOJI}}` | AI picks based on genre (⚔️ historical/war, 🚀 sci-fi, 🐉 fantasy, 🔍 thriller, 💌 romance, 📖 literary) |
| `{{BOOK_TITLE}}` | Forge Step 2 or draft import |
| `{{BOOK_TAGLINE}}` | AI generates from premise; 8–12 words |
| `{{REPO_URL}}` | Forge Step 8; use `#` if private, omit block if no GitHub |
| `{{CHAPTER_COUNT}}` | Start at 0; update on each chapter write |
| `{{CHAPTERS_DIR}}` | `Capitulos` (padrão) |
| `{{GENRE_BADGE}}` | URL-encoded genre string (e.g., `historical%20fiction`) |
| `{{PREMISE_PARAGRAPH}}` | Forge Step 4; expand to 2–3 sentences |
| `{{OPENING_QUOTE}}` | Optional; from user's draft or AI-suggested; remove block if none |
| `{{SCOPE_SUBTITLE}}` | Append `: {{YEAR_START}} – {{YEAR_END}}` if historical |
| `{{SCOPE_TABLE_ROWS}}` | From Forge Step 5 + user's outline if available |
| `{{PROJECT_ROOT_NAME}}` | Name of the project directory |
| `{{FIGURES_TABLE_ROWS}}` | Forge Step 5 characters; include life dates if historical |
| `{{KEY_EVENTS_LIST}}` | Historical events or plot beats from the Forge or draft |
| `{{WRITING_APPROACH_PARAGRAPH}}` | Forge Step 7 style reference + historical genre note |
| `{{PROGRESS_TABLE_ROWS}}` | One row per chapter, all start as Não iniciado |
| `{{SOURCES_SECTION}}` | Forge Step 1 draft sources or user-mentioned sources |
| `{{START_DATE}}` | Current month + year at time of initialization |

# The Story Forge — New Book Onboarding

This file governs the onboarding conversation when a user starts a new book. **Read this file in full before asking the user a single question.**

---

## When to Run The Story Forge

Run the Forge ONLY when ONE of these triggers occurs AND the memory bank does not yet exist in the default `Livro/` project folder (or an explicitly selected existing project).

- `"começar um livro"` / `"quero escrever um livro"`
- `"inicializar a memória do livro"` / `"criar um projeto de livro"`
- `"start a new book"`
- `"initialize memory bank"`
- `"let's start building"`
- `"help me write a book"`
- `"new book project"`

**Se os arquivos essenciais de `Livro/Memoria_do_Livro/Essencial/` já existirem, pule o Forge.** O projeto já foi inicializado; consulte a memória e ajude o autor.

---

## Core Principles

1. **One question at a time.** Never stack multiple questions in one message.
2. **Everything is optional.** If the user says "pular", "não sei", "tanto faz", "skip", or gives a blank answer — accept it and move on.
3. **Run once, never again.** After the Forge completes and files are initialized, never repeat this onboarding process. In future sessions, read the memory bank silently and begin.
4. **No repeated pinging.** If the user seems in a rush (e.g., says "comece agora", "pule tudo", "just start", or "initialize now") — skip all remaining questions, use reasonable defaults, and initialize immediately.
5. **Draft-first.** If the user provides existing material (a draft, outline, notes, file path), extract everything you can from it and skip questions already answered by that material.
6. **Respect the user's time.** Keep each question brief. If the user gives a short answer, accept it. Don't ask follow-ups unless something is genuinely ambiguous and important.
7. **Idioma:** Converse em português brasileiro e use-o como padrão para o
   livro. Se o autor escolher outro idioma ou variedade, respeite sua escolha.
   Adapte os exemplos e perguntas abaixo ao idioma da conversa.
8. **Pasta padrão do projeto:** Cada repositório/workspace contém um livro.
   Não pergunte onde criá-lo: use `<raiz-do-repositório>/Livro/` ou, se não
   houver repositório, `<raiz-do-workspace>/Livro/`. Se `Livro/` já contiver
   uma memória de livro, trate-a como projeto existente; não crie outro
   diretório nem sobrescreva o projeto. Se o autor pedir explicitamente outro
   local, respeite essa instrução.

---

## The Forge Flow

### Step 0a — Spinoff Check

**Before anything else**, check if the user's request is a spinoff / companion book / same-world new story.

Spinoff trigger phrases:
- "obra derivada" / "livro no mesmo universo" / "história sobre [personagem]"
- "prequela" / "história paralela"
- "spinoff" / "spin-off"
- "companion book"
- "same world, different story" / "same universe"
- "story about [secondary character]"
- "prequel" (if cast or premise differs substantially)
- "side story"

If **any** trigger is present → **Stop this flow. Read `references/spinoff_guide.md` in full and follow the Spinoff Forge instead.** Do not run any steps below.

---

### Step 0b — Fast-Track Check

Before asking anything, check if the user's initial message already contains enough information to start. If yes, skip to Step 9 (Summary & Approval).

If the user says anything like:
- "comece agora" / "pule todas as perguntas" / "preencho depois"
- "just start"
- "skip everything" / "skip all questions"
- "initialize now"
- "I'll fill in details later"

→ **Immediately initialize with defaults and skip all Forge questions.**

**Before leaving this step on either fast track:** if the request or provided material involves real historical figures, real events, or a real era, apply **Historical Genre Features** (see below) and record it in the project brief. Skipping questions never skips these rules.
Record the selected ebook language in the project brief's `Idioma` field;
when none was selected, use `pt-BR` even on the fast track.

---

### Step 0c — Workflow Overview

For a new project that will continue through the standard Forge questions,
present this overview **before Step 1**. Adapt it to the conversation and the
book type, but do not add a question to the overview:

> Antes de começarmos, vou explicar brevemente o caminho até termos o manuscrito e, se você quiser, os elementos visuais do livro. Vamos adaptar as etapas ao tipo de livro e ao que você já tiver pronto. Farei uma pergunta de cada vez; você pode pular qualquer uma. Se enviar anotações ou um rascunho, aproveito o que já estiver definido e evito perguntas repetidas.
>
> 1. **Conhecer o projeto:** entender a ideia, o gênero, o público, o objetivo e o estilo; desenvolver o mundo e os personagens quando forem importantes.
> 2. **Planejar:** organizar a estrutura geral e planejar capítulos ou seções. Podemos aprofundar cenas e ritmo quando isso ajudar.
> 3. **Escrever:** produzir o texto em sequência e manter a memória do livro atualizada.
> 4. **Revisar:** ajustar linguagem, voz e ritmo, e conferir a continuidade do conjunto. Se houver fatos que precisem de pesquisa, vamos registrá-los e verificar as pendências.
> 5. **Criar os elementos visuais (opcional):** planejar e, se você quiser, criar ilustrações e a capa, de acordo com o livro e o formato desejado.
> 6. **Montar o manuscrito:** depois da revisão final, podemos reunir o texto em `Manuscrito/LIVRO_COMPILADO.md` e, se você quiser, exportá-lo para Word ou EPUB.
>
> Você acompanha as decisões em cada etapa, e podemos pausar ou ajustar o caminho. Para começar, vou perguntar se você já tem algum material do livro.

Do not present this overview when the Story Forge is skipped because the
project already has a memory bank, the request triggers the Spinoff Forge, or
the user explicitly fast-tracks and asks to skip the onboarding questions.
After the overview, continue with Step 1 and ask only its single question.

---

### Step 1 — Draft Import

Ask **only this**:

> "Você já tem algum material, como planejamento, rascunho ou anotações? Pode enviar o caminho de um arquivo, colar o conteúdo ou dizer 'pular'."

- If user provides material: extract author name, title, genre, characters, setting, and any other relevant details. Pre-fill answers for subsequent steps.
- If user says no/skip: proceed to Step 2.

---

### Step 2 — Author & Title

Ask:

> "Qual é seu nome ou pseudônimo e você já tem um título, mesmo provisório? Você pode pular qualquer resposta."

Accept whatever they give. Single-word answers are fine.

---

### Step 3 — Genre

Present the following menu and ask the user to pick one (or describe their own):

> "Qual gênero, formato ou abordagem combina mais com seu livro? Escolha um número, diga o nome ou descreva outra opção:"

```
FICÇÃO
 1. Ficção literária
 2. Ficção histórica
 3. Fantasia
 3a. Fantasia épica
 3b. Fantasia mitológica ou folclórica
 3c. Fantasia sombria
 3d. Fantasia histórica
 4. Ficção científica
 4a. Ficção científica fundamentada na ciência
 4b. Aventura espacial
 4c. Distopia ou pós-apocalipse
 4d. Ficção cibernética ou biotecnológica
 5. Suspense
 5a. Suspense político
 5b. Espionagem
 5c. Crime
 5d. Suspense psicológico
 6. Terror
 6a. Terror gótico
 6b. Terror folclórico ou cósmico
 6c. Terror psicológico
 7. Romance
 7a. Romance contemporâneo
 7b. Romance histórico
 7c. Romance paranormal
 8. Aventura ou ação
 9. Mistério ou investigação
 10. Literatura juvenil
 11. Literatura infantil ou infantojuvenil
 12. Coletânea de contos

NÃO FICÇÃO
 13. História narrativa
 14. Biografia ou memórias
 15. Divulgação científica ou história da tecnologia
 16. Negócios, autoajuda ou guia prático

ABORDAGEM TEMÁTICA
 17. Literatura cristã (pode combinar com ficção ou não ficção)
     - Teologia ou estudo bíblico
     - Biografia, memórias ou testemunho
     - História real
     - Devocional, apologética ou guia prático
     - Ficção com temática cristã

 18. Outro — descreva
```

Accept any answer — a number, a genre name, a mix (e.g., "historical fantasy"), or a free description.

**If the user picks 2, 3d, 7b, 13, or 14 about a historical figure, or mentions real historical figures/events or a real era:**
→ Apply **Historical Genre Features** (see section below).

**If the user picks a genre with subgenres (3–7) and hasn't specified one:**
→ Ask ONE follow-up: *"Você prefere algum subgênero — [liste as opções]? Ou podemos manter uma escolha geral."*

**If the user picks 17 without specifying the format:**
→ Ask ONE follow-up: *"Qual formato você imagina: teologia ou estudo bíblico, biografia ou memórias, testemunho, história real, devocional ou apologética, ficção cristã, ou outro?"*

For theology or Bible study, do not assume a denomination, doctrinal tradition,
or Bible translation. Ask which tradition or translation to follow when it
materially affects the requested work. For biographies, testimony, or real
history involving real people, events, or periods, apply **Historical Genre
Features** where relevant.

**If the user picks 11:** use `references/childrens_book_craft.md`.

**If the user picks 13, 14, or 15, or selects biography/history under 17:** use `references/popscience_history_rules.md` where it fits the book.

**After the genre is settled:** make the one-time companion skill offer described in Workflow 1, step 0a of `SKILL.md`.

---

### Step 4 — Story Core

Ask:

> "Sobre o que é a história? Conte em uma ou duas frases ou diga 'pular' se ainda não souber."

If the user gives a premise, great. If they skip, note it as TBD in the project brief.

---

### Step 5 — Characters & World

Ask:

> "Conte sobre o personagem principal e o cenário: quem é essa pessoa e onde e quando a história se passa? Você pode pular o que ainda não souber."

Accept partial answers. If nothing is provided, mark as TBD.

---

### Step 5b — Emotional Core (Optional)

Only ask if conversation is flowing naturally. If the user seems in a hurry, skip it:

> "Qual sentimento ou questão mais profunda sua história explora? O que você gostaria que o leitor sentisse ao terminar? Se preferir, diga 'pular'."

Accept whatever they give — a feeling, a question, a single word. Store as "North Star" in the project brief. If skipped, mark as TBD.

**Examples of good North Stars:**
- "The weight of watching something you love disappear."
- "What it means to hold power you never asked for."
- "Can loyalty survive ambition?"

---

### Step 5c — Narrative Structure (Optional)

Only ask if the user hasn't already described their structure:

> "Você já pensou em uma estrutura narrativa? Escolha uma opção, descreva outra ou diga 'pular':"

```
1. Três atos — apresentação → confronto → resolução
2. Jornada do herói — mundo cotidiano → chamado → provação → retorno
3. Arco literário — foco no personagem e em sua jornada interior
4. Múltiplas linhas do tempo — narrativas paralelas que se encontram
5. Episódica — capítulos ligados por um tema
6. Outra — descreva
```

Accept any answer. Store the choice. If skipped, the AI will infer structure from the story as it develops.

---

### Step 6 — Book and Dialogue Language (Optional)

Use Brazilian Portuguese for the book unless the author has chosen another
language. If the language is already clear, do not ask again. Otherwise ask:

> "O livro será em português brasileiro ou você prefere outro idioma?"

Accept the answer or "pular"; skipping keeps Brazilian Portuguese as the
default. Record the ebook language code as `pt-BR` in the project brief's
`Idioma` field unless the author selected another language. If appropriate
and not already specified, ask separately:

> "Você gostaria de usar alguma variedade regional ou outro idioma nas falas?"

Accept the preference or "pular"; do not confuse dialogue variety with the
main language of the book.

---

### Step 7 — Style & Scope (Optional)

Only ask this if conversation is flowing naturally. If the user seems in a hurry, skip it:

> "Há alguma referência de estilo que você queira indicar? E qual é a extensão aproximada do livro? As duas respostas são opcionais."

---

### Step 7b — Voice Sample (Optional)

Ask only if the user has existing writing and the conversation is flowing:

> "Se tiver uma amostra de escrita sua, você pode compartilhá-la para eu conhecer sua voz. Se preferir, diga 'pular'."

After initialization, read Portuguese samples in context; the current
`book.py voice` patterns are calibrated for English. For English, run
`book.py voice <file>`. Use only writing by the author, never AI-generated text.

---

### Step 8 — GitHub Visibility (Optional)

Only ask if the user hasn't mentioned GitHub yet:

> "Você pretende publicar o projeto no GitHub? Se sim, ele será público ou privado? Você também pode pular esta pergunta."

Store the answer as one of: `public`, `private`, `none`.

---

### Step 9 — Summary & Approval

Present a concise project brief:

```
Até agora temos:

Título: [título ou a definir]
Autor: [nome ou a definir]
Gênero: [gênero]
Premissa: [resumo ou a definir]
Protagonista: [nome ou descrição]
Cenário: [ou a definir]
Idioma do livro: [idioma escolhido; padrão: português brasileiro]
Idioma ou variedade nas falas: [preferência ou a definir]
Estilo: [ou a definir]
Amostra de voz: [informada ou não]
GitHub: [público, privado ou não informado]

Está pronto para começar ou deseja ajustar algo?
```

Com a aprovação, crie ou inicialize o projeto em `Livro/`, conforme Core
Principles, sem perguntar o caminho. Copie a memória apenas se isso não
sobrescrever arquivos existentes, preencha os arquivos essenciais e gere
`LEIA-ME.md`.

---

## Historical Genre Features

**Applies when:** genre is historical, narrative history, biographical, or historical fantasy — OR the user mentions real historical figures or events.

### Rules
- All dates, names, battle outcomes, and biographical facts default to historically recorded values.
- If the user wants a fictional element (invented character, altered timeline, fictitious event), they prefix it with `[FICCAO]` in conversation or in their draft. The AI accepts it, marks it as `[FICCAO]` in the memory bank, and never treats it as historical fact.
- When encountering gaps or disputed facts, the AI flags them:
 > *"As fontes não são conclusivas sobre a data de X. Você prefere usar a data mais citada ou indicá-la como aproximada?"*
- Historical accuracy applies to: names, dates of birth/death, battles, political events, titles, geographic names, and genealogy.
- It does **not** constrain: prose style, dialogue, interiority, or narrative framing — those are the author's creative domain.

### Title & Honorific Timeline Rule (CRITICAL)

Historical figures must be addressed **only by the titles and honorifics they held at the specific point in the narrative timeline.** A title earned later in life must NOT be applied retroactively to earlier periods.

**The rule:** For every named historical figure, record:
1. Their name at birth / before titles
2. Each title or honorific they received and the **exact date / event** that conferred it
3. Their full formal address after each title was conferred

The AI applies the correct form of address based on where the narrative currently sits in the timeline.

**Canonical examples:**

| Figure | Before title | Title conferred | Correct address after |
|---|---|---|---|
| Shivaji | Shivaji (no prefix) | Crowned Chhatrapati at Raigad, June 1674; title *Kshatriyakulavatamsa Kshatriyapati* conferred | Chhatrapati Shivaji Maharaj |
| Pratap Singh | Pratap Singh (prince) | Became Maharana of Mewar after Udai Singh II's death, 1572 | Maharana Pratap |
| Bajirao I | Bajirao (son of Balaji Vishwanath) | Appointed Peshwa in 1720 by Chhatrapati Shahu | Peshwa Bajirao / Bajirao Peshwa |

**In practice:**
- If a scene is set before 1674, refer to: *Shivaji* (not Chhatrapati Shivaji Maharaj)
- If a scene is set after June 1674, refer to: *Chhatrapati Shivaji Maharaj*
- If writing about Pratap Singh before 1572: *Pratap Singh* or *Kunwar Pratap*
- If writing about him after 1572: *Maharana Pratap*

**Recording in memory bank:** When a new historical figure is added to `mundo_e_personagens.md`, always include a `Title Timeline` section:
```
### [Figure Name]
- Birth name: ...
- Title Timeline:
 - [Date/Event]: received title "..."; address changes to "..."
 - [Date/Event]: received title "..."; address changes to "..."
- Current address in narrative (as of chapter X): ...
```

**When the AI is uncertain** about when a title was conferred:
> *"Não tenho certeza da data em que [pessoa] recebeu o título '[título]'. Você tem uma fonte ou prefere que eu indique uma data aproximada e registre a dúvida?"*

---

## After the Forge — Never Repeat

Once the Forge has run and the memory bank files exist:
- **Do not run the Forge again**, ever, in any session.
- **Do not ask any of these setup questions** in future sessions.
- In all future sessions: silently read memory bank files and assist with the current task.

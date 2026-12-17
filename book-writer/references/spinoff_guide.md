# Spinoff Guide — New Stories in Shared Worlds

Read this file in full when the user wants to create a spinoff, companion book, or any new story that shares characters, world, or lore with an existing project.

---

## Definitions

| Type | Definition |
|------|------------|
| **Spinoff** | A new, standalone book set in the same world or with some of the same characters as a parent project, but with a different central protagonist, plot, or time period |
| **Companion Book** | A spinoff told from a secondary character's POV, or exploring a side event from the parent's timeline |
| **Sequel** | A continuation of the same protagonist's story — use the standard multi-book workflow, not this guide |
| **Prequel** | A story set before the parent — same protagonist lineage; use this guide if the cast or premise differs substantially |
| **Same-World New Story** | Entirely new characters in the same world with no direct cast overlap |

If the user is unsure, ask: *"Você quer continuar a história principal do mesmo protagonista ou começar outra história no mesmo universo?"*

---

## Trigger Phrases

Activate the Spinoff Forge when the user says any of:
- "obra derivada", "livro no mesmo universo" ou "história sobre [personagem]"
- "prequela" ou "história paralela"
- "spinoff" / "spin-off"
- "companion book"
- "same world, different story" / "same universe"
- "story about [secondary character]"
- "prequel" (if the cast or premise differs substantially from the parent)
- "side story"

---

## The Spinoff Forge

A lighter version of The Story Forge, focused on *what carries over* and *what is new*. Ask questions one at a time; everything is skippable.

### Step 1 — Identify the Parent Project

> "De qual projeto existente esta história deriva? Informe o nome ou o caminho da pasta para que eu consulte a memória do livro original."

Read the parent's `Memoria_do_Livro/Essencial/` files silently before asking anything else.

---

### Step 2 — Inheritance Declaration

> "Quais elementos do projeto original você quer aproveitar nesta história, como personagens, mundo ou tecnologia? O que será novo?"

Use their answer to populate the **Inheritance Table** (see below). If they skip, infer reasonable defaults from the parent's memory bank and confirm with one follow-up.

---

### Step 3 — New Protagonist

> "Quem será o personagem central? Pode ser alguém do livro original ou um personagem novo."

---

### Step 4 — New Premise & Time Period

> "Qual é a ideia central da história? Em que momento ela acontece em relação ao livro original? Você pode pular o que ainda não souber."

---

### Step 5 — Style Divergence (Optional)

> "Esta história deve ter voz e tom próprios ou seguir o estilo do livro original? Você pode descrever a diferença ou pular."

---

### Step 6 — Summary & Approval

Present a concise brief:

```
Até agora temos:

Projeto original: [nome]
Título da obra derivada: [título ou a definir]
Protagonista: [nome ou a definir]
Época: [antes, durante ou depois da obra original; ou a definir]
Premissa: [resumo ou a definir]
Elementos herdados: [lista]
Elementos novos: [lista]
Estilo: [igual ao original ou distinto — descrição]

Está pronto para começar ou deseja ajustar algo?
```

On approval → run spinoff initialization (see below).

---

## Directory Structure

Spinoffs live as siblings to the parent project's content directories, under their own named folder:

```
<project-root>/
├── Capitulos/                    ← parent chapters
├── Planejamento/                    ← parent outlines
├── Memoria_do_Livro/            ← memória do projeto original
└── <spinoff-name>/
    ├── Capitulos/                ← spinoff chapters
    ├── Planejamento/
    │   ├── Capitulos/
    │   └── Plano_Geral.md
    ├── Memoria_do_Livro/
    │   ├── Essencial/
    │   │   ├── resumo_do_projeto.md       ← FRESH
    │   │   ├── estrutura_da_historia.md   ← FRESH
    │   │   ├── contexto_atual.md          ← FRESH
    │   │   ├── progresso.md               ← FRESH
    │   │   └── mundo_e_personagens.md     ← LINKS to parent + new sections
    │   └── Estilo/
    │       └── guia_de_estilo.md       ← FORKED or FRESH
    ├── Pesquisa/
    ├── Revisoes/
    └── Manuscrito/
```

For same-world new stories (no shared characters at all), the parent memory bank still acts as the lore source — read it but don't copy it.

---

## Inheritance Model

| Memory Bank File | Treatment | Rule |
|---|---|---|
| `mundo_e_personagens.md` | **Reference-Based** | Insert relative links pointing directly to the parent's `mundo_e_personagens.md` for shared characters and settings. Do NOT copy parent profiles. Append spinoff-only characters below. |
| `guia_de_estilo.md` | **Forked or Fresh** | Author's choice (Step 5 of Spinoff Forge). Copy parent style or start fresh. |
| `resumo_do_projeto.md` | **Fresh** | New title, premise, protagonist. Reference parent title under "Connected Projects". |
| `estrutura_da_historia.md` | **Fresh** | New themes, arcs, emotional core. |
| `registro_de_continuidade.md` | **Fresh** | List inherited characters and facts the spinoff depends on. |
| `contexto_atual.md` | **Fresh** | Tracks spinoff-specific current status. |
| `progresso.md` | **Fresh** | Tracks spinoff chapter completion. |
| `Planejamento/` | **Fresh** | Spinoff-specific outlines only. |
| `Capitulos/` | **Fresh** | Spinoff chapters only. |

### Marking Inherited Content

In the spinoff's `mundo_e_personagens.md`, reference any character inherited from the parent using a relative Markdown file link pointing to their specific profile section:

```markdown
## [Nome do personagem]
> *Herdado de: [Personagem da obra original](../../../Memoria_do_Livro/Essencial/mundo_e_personagens.md#character-heading)*

### Desenvolvimentos em [Título da obra derivada]
[Registre apenas mudanças ou ações próprias desta obra. Não copie o perfil original.]
```

Link to the character's heading rather than line numbers, because the parent file keeps growing. Keep each inherited character under their own heading in the parent so the link stays valid.

This avoids data duplication ("split-brain" syndrome) while allowing the writing agent to read the parent source of truth directly.

---

## Shared Canon Rules

These rules prevent parent and spinoff from contradicting each other:

1. **Parent canon is read-only in the spinoff by default.** The spinoff can expand on or reference parent events, but cannot retroactively change them.
2. **Fate of inherited characters** — if the spinoff reveals a significant fate or change for a character who still has an open arc in the parent, flag it:
 > *"Atenção à continuidade: o destino de [personagem] nesta obra pode afetar seu arco ainda aberto no livro original. Confirme com o autor antes de escrever."*
3. **Timeline consistency** — use the parent's timeline as the fixed reference. Note spinoff events relative to parent chapters.
4. **Worldbuilding changes** — if the spinoff introduces new world facts (new factions, locations, technology), note them as `[ADICAO A OBRA DERIVADA]` and optionally backport them to the parent's memory bank.

---

## Cross-Reference Protocol

When updating the spinoff's memory bank after a chapter:

1. Check if any written event **contradicts** a fact in the parent's `mundo_e_personagens.md` or timeline. If yes, flag it before saving.
2. Check if any written event **adds new canon** that the parent should know about. If yes, note it at the bottom of the spinoff's `contexto_atual.md`:

```markdown
## Adições propostas à obra original
- [Capítulo X da obra derivada]: [Nome] estabeleceu [fato]. Considerar inclusão no mundo_e_personagens.md da obra original.
```

3. Only backport to the parent's memory bank with explicit author approval.

---

## Spinoff Initialization Steps

On approval of the Spinoff Forge summary:

1. Create the spinoff directory structure inside the project root (see Directory Structure above).
2. Copy the memory bank asset template into `<nome-da-obra-derivada>/Memoria_do_Livro/`.
3. For `mundo_e_personagens.md` — construct relative Markdown links pointing directly to the inherited characters and world-building sections inside the parent's `mundo_e_personagens.md` file. Append new spinoff-specific characters below these references.
4. For `guia_de_estilo.md` — copy from parent (if "same") or start fresh (if "different").
5. Fill `resumo_do_projeto.md` with the spinoff's premise, protagonist, and a "Connected Projects" entry pointing to the parent.
6. Gere `LEIA-ME.md` para a obra derivada ou uma seção no `LEIA-ME.md` principal, indicando a relação entre os projetos.
7. Announce initialization complete and offer to begin outlining.

---

## Memory Bank Reading Protocol (Spinoff Sessions)

At the start of every spinoff session:

1. Read `<nome-da-obra-derivada>/Memoria_do_Livro/Essencial/contexto_atual.md`, then load other spinoff files by task using the Smart-Reading Protocol.
2. Read the linked sections of the parent's `Memoria_do_Livro/Essencial/mundo_e_personagens.md` when shared characters or world facts are involved.
3. Do NOT re-read the entire parent's memory bank every session — only the world/character file unless a specific continuity question arises.

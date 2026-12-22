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

---

## The Spinoff Forge

A lighter version of The Story Forge, focused on *what carries over* and *what is new*. Ask questions one at a time; creative questions are optional, but the original material is required for initialization.

### Step 1 — Identify the Parent Project

Se `Obra_de_Referencia/` já contiver a obra original indicada pelo autor, use essa cópia. Caso contrário, peça o arquivo ou a pasta da obra original:

> "Qual é o arquivo ou a pasta da obra original que devo usar como referência?"

Consulte o material fornecido; se houver uma memória do livro, leia os arquivos essenciais pertinentes. Se o material ainda não estiver disponível, peça-o antes de inicializar a derivada. Não invente uma obra de referência.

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

O repositório/workspace desenvolve apenas a obra derivada. A obra original
fica em uma pasta separada para consulta:

```
<raiz-do-repositorio-ou-workspace>/
├── Obra_de_Referencia/           ← cópia da obra original, somente para consulta
│   └── ...                       ← arquivos originais fornecidos pelo autor
└── Livro/                        ← única obra em desenvolvimento
    ├── Capitulos/
    ├── Ilustracoes/
    ├── Planejamento/
    │   ├── Capitulos/
    │   └── Plano_Geral.md
    ├── Memoria_do_Livro/
    │   ├── Essencial/
    │   ├── Estilo/
    │   └── Producao/
    ├── Pesquisa/
    ├── Revisoes/
    └── Manuscrito/
```

Se a origem for uma pasta de livro, copie seu conteúdo diretamente para
`Obra_de_Referencia/`, preservando sua estrutura. Se for um arquivo, copie-o
para essa pasta. Não mova nem altere a origem. Não copie uma pasta para dentro
dela mesma. Caso a referência já contenha arquivos, não sobrescreva nem
mescle conteúdo automaticamente; confirme se é a obra correta e peça orientação
em caso de conflito.

Se `Livro/` já contiver outra obra, inclusive a original, preserve-a. Explique
o conflito e peça orientação ou um novo workspace; não mova arquivos nem crie
outra pasta para a derivada como alternativa automática. Se `Livro/` já for a
derivada solicitada, continue o projeto existente.

Quando houver apenas um manuscrito sem memória estruturada, consulte-o como
fonte; registre as informações pertinentes e suas referências na memória da
derivada, sem criar links para arquivos inexistentes nem inventar fatos.

---

## Inheritance Model

| Memory Bank File | Treatment | Rule |
|---|---|---|
| `mundo_e_personagens.md` | **Reference-Based** | Link to existing source files and sections in `Obra_de_Referencia/`. Add spinoff-only characters below; if there is no structured profile, record supported facts and cite the source. |
| `guia_de_estilo.md` | **Forked or Fresh** | Author's choice (Step 5 of Spinoff Forge). Copy parent style or start fresh. |
| `resumo_do_projeto.md` | **Fresh** | New title, premise, protagonist. Reference parent title under "Connected Projects". |
| `estrutura_da_historia.md` | **Fresh** | New themes, arcs, emotional core. |
| `registro_de_continuidade.md` | **Fresh** | List inherited characters and facts the spinoff depends on. |
| `contexto_atual.md` | **Fresh** | Tracks spinoff-specific current status. |
| `progresso.md` | **Fresh** | Tracks spinoff chapter completion. |
| `Planejamento/` | **Fresh** | Spinoff-specific outlines only. |
| `Capitulos/` | **Fresh** | Spinoff chapters only. |

### Marking Inherited Content

Quando a cópia da obra original tiver uma memória estruturada com o perfil do
personagem, use um link relativo a partir de
`Livro/Memoria_do_Livro/Essencial/mundo_e_personagens.md`:

```markdown
## [Nome do personagem]
> *Herdado de: [Personagem da obra original](../../../Obra_de_Referencia/Memoria_do_Livro/Essencial/mundo_e_personagens.md#personagem)*

### Desenvolvimentos em [Título da obra derivada]
[Registre apenas mudanças ou ações próprias desta obra. Não copie o perfil original.]
```

Substitua `#personagem` pela âncora real e verifique se o arquivo e a seção
existem. A cópia da referência é somente para consulta; não altere sua
estrutura para criar o link.

---

## Shared Canon Rules

These rules prevent parent and spinoff from contradicting each other:

1. **Parent canon is read-only in the spinoff by default.** The spinoff can expand on or reference parent events, but cannot retroactively change them.
2. **Fate of inherited characters** — if the spinoff reveals a significant fate or change for a character who still has an open arc in the parent, flag it:
 > *"Atenção à continuidade: o destino de [personagem] nesta obra pode afetar seu arco ainda aberto no livro original. Confirme com o autor antes de escrever."*
3. **Timeline consistency** — use the parent's timeline as the fixed reference. Note spinoff events relative to parent chapters.
4. **Worldbuilding changes** — if the spinoff introduces new world facts (new factions, locations, technology), note them as `[ADICAO A OBRA DERIVADA]` in the spinoff's memory. Do not change the reference automatically.

---

## Cross-Reference Protocol

When updating the spinoff's memory bank after a chapter:

1. Check if any written event **contradicts** a fact in the parent's `mundo_e_personagens.md` or timeline. If yes, flag it before saving.
2. Check if any written event **adds new canon** that the parent should know about. If yes, note it at the bottom of the spinoff's `contexto_atual.md`:

```markdown
## Adições propostas à obra original
- [Capítulo X da obra derivada]: [Nome] estabeleceu [fato]. Considerar inclusão no mundo_e_personagens.md da obra original.
```

3. Do not modify the reference or the external original automatically. Discuss any proposed change with the author.

---

## Spinoff Initialization Steps

On approval of the Spinoff Forge summary:

1. Verifique a origem, os conflitos e `Livro/` conforme a estrutura acima. Se a referência estiver ausente ou houver conflito, peça orientação antes de prosseguir.
2. Copie a obra original para `Obra_de_Referencia/` sem alterar a origem. Se a cópia correta já estiver lá, reutilize-a.
3. Inicialize `Livro/` com a estrutura e os modelos usuais da skill, sem sobrescrever arquivos existentes.
4. Preencha `mundo_e_personagens.md` com links para seções existentes da referência e informações novas da derivada; se não houver memória estruturada, cite os arquivos de origem disponíveis.
5. Para `guia_de_estilo.md`, aproveite o estilo da referência quando o autor escolher e o arquivo existir; caso contrário, comece pelo modelo e registre eventuais lacunas.
6. Preencha o resumo e a memória da derivada, registrando sua relação com a obra original. Gere `Livro/LEIA-ME.md` conforme as regras usuais de preservação.
7. Anuncie a inicialização e ofereça começar o planejamento.

---

## Memory Bank Reading Protocol (Spinoff Sessions)

At the start of every spinoff session:

1. Leia `Livro/Memoria_do_Livro/Essencial/contexto_atual.md` e carregue os demais arquivos da derivada conforme a tarefa.
2. Consulte os trechos vinculados de `Obra_de_Referencia/` quando personagens ou fatos compartilhados forem relevantes.
3. Não releia toda a obra original em cada sessão; consulte somente o material necessário.

# Controle de pesquisa

**Purpose:** To systematically track all uncertain facts, unverified historical claims, or placeholder details that need external research before the manuscript is finalized. Prevents unresolved flags from shipping into the final draft silently.

Atualize este arquivo sempre que um marcador `[PESQUISA NECESSARIA: descrição]` for colocado em um capítulo ou plano.

---

## Itens pendentes

| ID | Chapter | Flag Description | Priority | Source to Check | Status |
|----|---------|-----------------|----------|-----------------|--------|
| R-001 | {{TOKEN:Ch X}} | {{TOKEN:e.g., Was the Bosphorus strait navigable in winter 1453?}} | {{TOKEN:High / Medium / Low}} | {{TOKEN:e.g., Ottoman naval records, historian Runciman}} | Open |
| R-002 | {{TOKEN:Ch X}} | {{TOKEN:...}} | {{TOKEN:...}} | {{TOKEN:...}} | Open |

---

## Itens resolvidos

| ID | Chapter | Question | Answer / Decision | Source |
|----|---------|----------|-------------------|--------|
| R-00X | {{TOKEN:Ch X}} | {{TOKEN:Original question}} | {{TOKEN:Confirmed fact or creative decision made}} | {{TOKEN:Source used}} |

---

## Uso do marcador nos capítulos

When writing or reviewing chapters, mark unverified facts inline with:

```
[PESQUISA NECESSARIA: descrição breve do que precisa ser verificado]
```

Then immediately log it in the table above with a new ID. Do not leave flags in the manuscript without a corresponding tracker entry.

---

## Integration Notes for the AI
*Antes da compilação final, examine todos os capítulos em busca de `[PESQUISA NECESSARIA: descrição]` e confira este controle. Todos os itens devem estar resolvidos ou ter uma decisão criativa explícita.*

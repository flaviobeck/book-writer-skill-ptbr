# ADR 0001: Experiência em português brasileiro

- **Status:** Aceita
- **Data:** 2026-12-17

## Contexto

O repositório original oferece uma skill para auxiliar na escrita de livros,
mas suas instruções, documentação e ferramentas foram desenvolvidas para o
inglês. Este fork atende escritores que desejam criar livros em português
brasileiro.

Traduzir apenas a documentação não é suficiente: as regras de escrita e os
arquivos produzidos pelas ferramentas também fazem parte da experiência.

## Decisão

- A experiência do escritor será em português brasileiro: orientações,
  exemplos, mensagens, relatórios, modelos e documentação.
- Os nomes de pastas e arquivos do livro e os marcadores usados pelo escritor
  serão em português. Por exemplo, uma pasta de capítulos não deverá ser
  criada com o nome `Chapters`, e o marcador de pesquisa pendente será
  `[PESQUISA NECESSARIA: descrição]`.
- As instruções do agente e as verificações de escrita deverão ser adaptadas
  ao português brasileiro, preservando a voz e as escolhas do autor.
- Nomes de scripts e seus comandos e argumentos internos podem permanecer em
  inglês. O escritor conversa em português com o agente, que interpreta o pedido
  e usa as ferramentas necessárias, como `book.py check`.
- Comentários, variáveis e outros detalhes internos não precisam ser
  traduzidos. Informações e resultados apresentados ao escritor devem ser
  compreensíveis em português.
- O fork dará suporte apenas a projetos criados com sua versão em português.
  Projetos iniciados com a versão original em inglês deverão continuar usando
  o repositório original. Não haverá suporte de compatibilidade ou migração
  desses projetos neste fork.

Os nomes de arquivos e pastas aprovados estão registrados na
[tabela de nomes e formatos](../tabela-nomes-ptbr.md); detalhes não especificados
serão definidos durante a implementação.

## Consequências

- Renomeações e traduções de marcadores exigem alterações coordenadas nas
  instruções do agente, modelos, scripts, documentação e testes.
- As regras e ferramentas orientadas ao inglês precisam ser adaptadas ou ter
  suas limitações explicitadas; não basta traduzir suas mensagens.
- Atualizações provenientes do repositório original precisarão ser revisadas
  e adaptadas, inclusive quando modificarem código ou formatos de arquivos.
- A implementação deverá validar a criação e o uso de um projeto novo em
  português, incluindo as verificações e a exportação do livro.

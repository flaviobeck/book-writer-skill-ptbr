# Customizações para português brasileiro

## ADR 0001

**Experiência em português brasileiro**

- **Status:** Aceita
- **Data:** 2026-12-17

### Contexto

O repositório original oferece uma skill para auxiliar na escrita de livros,
mas suas instruções, documentação e ferramentas foram desenvolvidas para o
inglês. Este fork atende escritores que desejam criar livros em português
brasileiro.

Traduzir apenas a documentação não é suficiente: as regras de escrita e os
arquivos produzidos pelas ferramentas também fazem parte da experiência.

### Decisão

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
[tabela de nomes e formatos](tabela-nomes-ptbr.md); detalhes não especificados
serão definidos durante a implementação.

### Consequências

- Renomeações e traduções de marcadores exigem alterações coordenadas nas
  instruções do agente, modelos, scripts, documentação e testes.
- As regras e ferramentas orientadas ao inglês precisam ser adaptadas ou ter
  suas limitações explicitadas; não basta traduzir suas mensagens.
- Atualizações provenientes do repositório original precisarão ser revisadas
  e adaptadas, inclusive quando modificarem código ou formatos de arquivos.
- A implementação deverá validar a criação e o uso de um projeto novo em
  português, incluindo as verificações e a exportação do livro.

## Plano do projeto

### Objetivo

Oferecer a escritores uma skill para criar livros em português brasileiro, com
orientações, documentação, pastas e arquivos do livro, marcadores, mensagens e
relatórios apresentados em português.

As decisões de escopo estão registradas na [ADR 0001](#adr-0001).

### Escopo

- Adaptar instruções, exemplos e regras de escrita ao português brasileiro,
  preservando a voz e as escolhas do autor.
- Adaptar as ferramentas e os arquivos gerados, não apenas traduzir a
  documentação.
- Manter nomes e comandos internos dos scripts em inglês quando apropriado; o
  agente interpreta os pedidos do escritor em português e executa as ferramentas.
- Suportar somente projetos criados com a versão em português deste fork.
- Usar `[PESQUISA NECESSARIA: descrição]` para indicar pesquisa pendente.

Estão fora do escopo a compatibilidade ou migração de projetos criados com a
versão original, a tradução de detalhes internos invisíveis ao escritor e a
alteração da licença, dos créditos ou do histórico original.

### Mapeamento

| Área | Tratamento |
|---|---|
| [Instruções da skill](../book-writer/SKILL.md) e [referências](../book-writer/references) | Adaptar comportamento, regras linguísticas, exemplos e conteúdos gerados. |
| [Banco de memória](../book-writer/assets/book-memory-bank), incluindo modelos | Traduzir arquivos e nomes visíveis; coordenar os formatos com os scripts. |
| [Scripts de produção](../book-writer/assets/book-memory-bank/Producao/Scripts) e [regras do Vale](../book-writer/assets/book-memory-bank/Producao/Vale) | Adaptar a lógica necessária ao português sem exigir tradução dos nomes e comandos internos. |
| [README](../README.md) e [documentação de uso](../docs) | Traduzir instalação, recursos, estrutura e exemplos de uso. |
| [Testes](../tests) e [verificação do repositório](../scripts/check_repo.py) | Ajustar e acrescentar testes para os comportamentos modificados; não é necessário traduzir detalhes internos. |
| [Licença](../LICENSE), [créditos](../book-writer/THIRD_PARTY_NOTICES.md) e [histórico da origem](../CHANGELOG.md) | Preservar os conteúdos originais; registrar mudanças próprias no [histórico do fork](CHANGELOG.md). |

### Etapas

#### 1. Definir o padrão da experiência — prioridade alta

- Nomes em português para pastas, arquivos e campos do livro aprovados em
  17/12/2026; consultar a [tabela de nomes e formatos](tabela-nomes-ptbr.md).
- Estabelecer o português brasileiro como padrão, respeitando as escolhas do
  autor.
- Identificar onde cada nome é criado, lido ou exibido, para coordenar as
  alterações entre agente, modelos, scripts, testes e documentação.

**Resultado:** padrão de nomes e regras para orientar as próximas etapas.

#### 2. Adaptar as instruções de escrita — prioridade alta

**Concluída:** instruções de escrita e revisão, exemplos e formatos de
comunicação adaptados ao português brasileiro, preservando a voz do autor.
Os caminhos e o marcador de pesquisa atuais permanecem até a adaptação
coordenada das ferramentas e dos modelos nas etapas 3 e 4. A tradução integral
dos modelos e da documentação de uso permanece nas etapas 4 e 5.

- Atualizar as instruções centrais e as referências do agente.
- Adaptar ortografia, gramática, pontuação, diálogos e exemplos ao português
  brasileiro, inclusive o uso de travessão em falas.
- Adaptar rimas, ritmo e alfabetização nos recursos infantis.
- Preservar a voz do autor e não tratar sinais estilísticos como prova de
  texto gerado por IA.

**Resultado:** o agente orienta a escrita e a revisão sem aplicar regras
inglesas inadequadas.

#### 3. Adaptar ferramentas e formatos — prioridade alta

**Concluída:** scripts de montagem, Word e EPUB, auditoria, continuidade,
marcadores de pesquisa e regras do Vale adaptados aos formatos aprovados em
português brasileiro. Os caminhos, nomes de exportação e o idioma padrão
`pt-BR` estão alinhados à tabela de nomes.

- Atualizar os scripts e as regras de auditoria para os novos nomes e formatos.
- Reconhecer falas com travessão e revisar padrões de auditoria e continuidade
  para português brasileiro.
- Reconhecer o marcador de pesquisa pendente e bloquear a exportação final
  enquanto houver pendências, preservando a opção de rascunho.
- Configurar o idioma correto na exportação e garantir que resultados e
  mensagens apresentados ao escritor sejam compreensíveis em português.
- Preservar os nomes e comandos internos dos scripts quando não houver motivo
  funcional para alterá-los.
- Verificar o suporte real das ferramentas opcionais antes de anunciar
  correção automática de português.

**Resultado:** as ferramentas funcionam com os nomes e marcadores em português
dos projetos criados pelo fork, mantendo comandos internos quando apropriado.

#### 4. Adaptar memória e modelos — prioridade média

**Concluída:** banco de memória, arquivos essenciais, estilos, produção e modelos
renomeados e traduzidos conforme a tabela aprovada. Campos, marcadores e
referências principais foram coordenados com as ferramentas da etapa 3.

- Traduzir e adequar os arquivos do banco de memória e os modelos de
  planejamento, personagens, capítulos, pesquisa e publicação.
- Coordenar campos e cabeçalhos traduzidos com os scripts que os interpretam.

**Resultado:** os arquivos gerados são compreensíveis ao escritor e funcionam
com o agente e as ferramentas.

#### 5. Traduzir a documentação de uso — prioridade média

**Concluída:** README, guia de uso, lista de recursos e guias do banco de
memória foram adaptados ao fork, com a instalação apontando para este
repositório e as limitações das verificações explicitadas. O procedimento de
atualização agora exige revisar código e formatos, além dos textos.

- Atualizar o README, o guia de uso, a lista de recursos e os guias de pastas,
  modelos e produção.
- Apontar a instalação para este fork e documentar suas limitações reais.
- Revisar o [processo de atualização de versões](versionamento.md):
  atualizações da origem também exigem revisão de código e formatos.

**Resultado:** o escritor consegue instalar e usar o fork com orientações
coerentes com a implementação.

#### 6. Validar o fluxo completo — obrigatório para conclusão

Criar um projeto novo de teste e verificar:

1. Inicialização e nomes dos arquivos do livro gerados para o escritor.
2. Planejamento, escrita e revisão de capítulos em português brasileiro.
3. Diálogos com travessão, acentos e atualização da memória.
4. Continuidade e pesquisa pendente.
5. Compilação e exportação, inclusive o idioma do EPUB.
6. Preservação do texto do autor e dos backups durante revisões.
7. Testes automatizados e verificação da documentação.

# Recursos

Resumo do que a skill Book Writer oferece. A assistente trabalha em português
brasileiro, respeitando as variedades regionais e as escolhas de estilo do autor.

## Escrita e planejamento

- Conversa de inicialização para definir gênero, premissa, personagens,
  extensão e preferências de linguagem.
- Planejamento geral, planos de capítulos, fichas de cena e planejamento de
  ritmo.
- Apoio a ficção, não ficção, biografia, história, divulgação científica,
  fantasia, suspense, romance e livros infantis.
- Apoio a literatura cristã, incluindo teologia, estudo bíblico, biografia,
  testemunho, história real e ficção com temática cristã.
- Revisão de rimas, ritmo e adequação vocabular para livros infantis.
- Construção de perfis de personagens, relações e referências do mundo.
- Geração de sinopse, texto de contracapa, carta de apresentação e logline a
  partir das informações do projeto.

## Memória e continuidade

O banco `Memoria_do_Livro/` guarda o resumo do projeto, estrutura da história,
personagens, registro de continuidade, progresso e preferências de estilo.
A assistente consulta e atualiza os arquivos relevantes conforme o trabalho
avança.

O registro de continuidade pode ajudar a revisar personagens, promessas,
segredos e fatos fixos. A ferramenta não compreende todo o contexto narrativo:
os resultados devem ser avaliados pelo autor.

## Revisão e preservação

- Revisões completas ou focadas em diálogo, detalhes sensoriais, ritmo e prosa.
- Leitura crítica sem consultar o planejamento, quando solicitada.
- Cópia de segurança do capítulo em `Revisoes/` antes de uma substituição.
- Resumo das alterações para que o autor possa aceitar, rejeitar ou restaurar.

## Pesquisa e publicação

- Marcador `[PESQUISA NECESSARIA: descrição]` para fatos que precisam de
  verificação.
- Bloqueio da exportação final enquanto houver marcadores em aberto; a opção
  `--draft` cria uma cópia de revisão.
- Compilação em ordem de prólogo, capítulos, interlúdios e epílogo.
- Exportação para DOCX e EPUB por meio do Pandoc.
- Idioma EPUB conforme o campo `Idioma` do projeto, ou `pt-BR` quando vazio.
- Orientações para planejar ilustrações e desenvolver conceitos de capa;
  ferramentas opcionais de estilo e gramática.

## Comandos disponíveis

O script `book.py`, incluído em `Memoria_do_Livro/Producao/Scripts/`, oferece:

| Comando | Função |
|---|---|
| `doctor` | Exibe o estado do projeto e ferramentas opcionais |
| `check` | Executa auditoria, continuidade e busca de pesquisa pendente |
| `audit` | Aponta padrões de prosa para leitura contextual |
| `voice` | Registra métricas de uma amostra de escrita do autor |
| `continuity` | Compara os capítulos com o registro de continuidade |
| `lint` | Executa Vale e Harper quando disponíveis |
| `export` | Cria DOCX e/ou EPUB |

As verificações e os serviços auxiliares não substituem a revisão humana. A
auditoria de prosa e o perfil de voz identificam padrões, não autoria por IA;
Vale, Harper e a análise automática de continuidade podem ter limitações em
português. Não trate os resultados como correção completa de ortografia ou
gramática.

## Estrutura gerada

```text
Livro/
├── Capitulos/
├── Planejamento/
├── Pesquisa/
├── Revisoes/
├── Manuscrito/
└── Memoria_do_Livro/
    ├── Essencial/
    │   └── Modelos/
    ├── Estilo/
    └── Producao/
        ├── Geracao_de_Imagens/
        ├── Scripts/
        └── Vale/
```

Consulte o [guia de uso](./GUIA_DE_USO.md) para instruções e exemplos.

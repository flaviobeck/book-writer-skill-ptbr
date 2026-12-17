# Banco de memória do livro

Esta pasta guarda o que o assistente precisa lembrar sobre o livro entre uma sessão e outra. O assistente lê e atualiza estes arquivos para você.

## Estrutura

```text
Memoria_do_Livro/
├── Essencial/
│   ├── resumo_do_projeto.md         Conceito, escopo e objetivos
│   ├── estrutura_da_historia.md     Temas, estrutura e padrões narrativos
│   ├── mundo_e_personagens.md       Regras do mundo e personagens
│   ├── registro_de_continuidade.md  Fatos verificáveis pelas ferramentas
│   ├── contexto_atual.md            Foco atual e índice da memória
│   ├── progresso.md                 Acompanhamento da conclusão
│   └── Modelos/                     Pontos de partida para documentos opcionais
├── Estilo/
│   ├── guia_de_estilo.md            Voz, tom e formatação
│   └── ignorar_na_auditoria.txt     Regras ou nomes ignorados pela auditoria
└── Producao/
    ├── Geracao_de_Imagens/          Instruções e modelos para capas
    ├── Scripts/                     Ferramentas, Word e EPUB
    └── Vale/                        Regras opcionais de estilo
```

Os arquivos do livro ficam fora desta pasta:

```text
SeuLivro/
├── Capitulos/      Prologo.md, Capitulo01.md, Interludio01.md, Epilogo.md
├── Planejamento/   Plano_Geral.md e planos de capítulos
├── Pesquisa/       Controle de pesquisa e relatórios
├── Revisoes/       Cópias antes das revisões
└── Manuscrito/     Arquivos compilados e exportados
```

## How to Use It

Converse com o assistente em português:

```text
Escreva o plano do capítulo 1
Escreva o capítulo 1
Atualize a memória
Verifique a continuidade
Revise o estilo do capítulo 3
Exporte o livro
```

A good rhythm is outline, review, draft, review, then update memory. Read each chapter as it is written, because early corrections are much easier than late ones.

## Exporting Your Book

Consulte [Producao/LEIA-ME.md](Producao/LEIA-ME.md) para verificações e exportação em Word e EPUB.

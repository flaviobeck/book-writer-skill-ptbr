<div align="center">

# 📚 Book Writer — português brasileiro

**Uma assistente de escrita que mantém a memória do seu livro.**

Planeje, escreva, revise e prepare seu livro para publicação, preservando a
continuidade dos personagens e da trama.

[![Versão](https://img.shields.io/badge/version-3.0.0-8957e5?style=flat-square)](./CHANGELOG.md)
[![Licença](https://img.shields.io/badge/licença-MIT-2ea043?style=flat-square)](./LICENSE)
[![Documentação](https://img.shields.io/badge/documentação-guia_de_uso-f78166?style=flat-square)](./docs/GUIA_DE_USO.md)

</div>

---

## Instalação

Instale esta versão da skill:

```bash
npx skills add https://github.com/flaviobeck/book-writer-skill-ptbr --skill book-writer
```

Para atualizar, use o comando de atualização do Skills CLI:

```bash
npx skills update book-writer
```

Converse com a skill em português brasileiro. O idioma padrão do livro também
é português brasileiro, mas você pode escolher outra língua ou variedade.

## Comece um livro

Peça, por exemplo:

```text
Quero começar um livro.
Escreva um livro infantil rimado sobre um dragão tímido para crianças de 4 a 6 anos.
Tenho algumas anotações; leia ./anotacoes.md.
```

A assistente conduz a criação do projeto e pode pular perguntas quando você
preferir. Ela cria a memória do livro com os nomes em português definidos para
este fork.

## O que a skill oferece

- **Memória persistente:** registra personagens, trama, mundo, estilo e progresso.
- **Planejamento:** ajuda com estrutura, planos de capítulos, fichas de cena e arcos.
- **Escrita e revisão:** trabalha com ficção, não ficção, história, divulgação científica e livros infantis.
- **Continuidade:** compara capítulos com o registro de fatos e sinaliza pontos para revisão.
- **Produção:** compila capítulos e exporta para Word e EPUB.
- **Publicação:** ajuda a preparar sinopse, texto de capa, carta de apresentação e prompts para capas.

## Exemplos de pedidos

| Pedido | O que acontece |
|---|---|
| `Vamos começar um livro` | Inicia a conversa de planejamento |
| `Escreva o capítulo 3` | Consulta a memória e redige o capítulo |
| `Planeje o capítulo 3` | Cria o plano do capítulo |
| `Revise o capítulo 2` | Faz uma revisão estruturada e preserva o texto original |
| `Verifique a continuidade` | Examina relações entre capítulos e memória |
| `Exporte o livro` | Compila e exporta os formatos solicitados |

## Estrutura do projeto

```text
MeuLivro/
├── Capitulos/          Texto do livro
├── Planejamento/       Plano geral e planos de capítulos
├── Pesquisa/           Pendências e relatórios
├── Revisoes/           Cópias de segurança antes de revisões
├── Manuscrito/         Arquivos compilados
└── Memoria_do_Livro/   Contexto persistente do livro
```

Os projetos devem ser iniciados com esta versão em português. Este fork não
oferece migração nem compatibilidade com projetos criados pela versão original.

## Ferramentas e limitações

As verificações dos scripts precisam de Python 3.8 ou superior. A exportação
precisa do [Pandoc](https://pandoc.org/installing.html). Vale, Harper e
EPUBCheck são opcionais.

A auditoria automática de prosa e o perfil de voz identificam padrões, não
provam autoria por IA nem substituem uma revisão em português. Vale, Harper e
as verificações de continuidade também podem ter limitações para português;
avalie os resultados em contexto. A exportação EPUB usa `pt-BR` quando o
projeto não especifica outro idioma.

## Documentação

[Guia de uso](./docs/GUIA_DE_USO.md) · [Recursos](./docs/RECURSOS.md) ·
[Histórico de versões](./CHANGELOG.md) ·
[Créditos](./book-writer/THIRD_PARTY_NOTICES.md)

---

<div align="center">
<sub>Licença MIT · Fork em português brasileiro de Book Writer.</sub>
</div>

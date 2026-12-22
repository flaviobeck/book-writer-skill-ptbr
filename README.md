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

## Novidades da versão 3.0.0-ptbr.1.0

Esta versão reúne recursos da versão 3.0 da origem e customizações para o fork
em português brasileiro.

### Da versão original

- **Sua voz:** usa uma amostra da escrita para ajudar a identificar padrões
  que podem destoar do estilo do autor.
- **Continuidade:** verifica fatos, nomes, mortes, segredos e promessas para
  ajudar a encontrar inconsistências.
- **Leitura crítica:** oferece uma leitura independente para apontar onde um
  capítulo prende a atenção ou perde ritmo.
- **Produção:** compila o manuscrito e exporta para Word e EPUB, com
  verificações para proteger arquivos existentes.

### Customizações do fork

- Adaptação para português brasileiro das instruções, documentação, memória
  do livro, modelos e ferramentas.
- Download de transcrições de vídeos do YouTube para a pesquisa do livro.
- Literatura cristã e seus formatos no menu de gêneros.
- Apresentação inicial do fluxo até a compilação opcional do manuscrito.

## Como começar

Não é necessário saber programar nem usar Git. A opção recomendada é usar o
Book Writer com o GitHub Copilot no VS Code. Também é possível usar o Claude
Code ou instalar a skill para o Codex.

### 1. VS Code com GitHub Copilot — recomendado

1. **Baixe os arquivos:** faça o [download da branch `release` em ZIP](https://github.com/flaviobeck/book-writer-skill-ptbr/archive/refs/heads/release.zip).
   Salve o arquivo no computador e descompacte-o em uma pasta local.
   Mantenha todos os arquivos e pastas extraídos.

   > Enquanto a versão em português não for publicada na branch `release`,
   > o download pode conter a versão anterior em inglês.

2. **Instale o VS Code:** baixe e instale o [Visual Studio Code](https://code.visualstudio.com/).
3. **Abra a pasta:** no VS Code, escolha **Arquivo > Abrir Pasta** e selecione
   a pasta descompactada que contém `book-writer` e `README.md`. Se o programa
   perguntar se você confia nos autores, confirme apenas se confiar nos
   arquivos baixados. Não é preciso clonar o repositório, instalar Git ou
   vincular a pasta ao GitHub.
4. **Instale o Copilot:** abra **Extensões** na barra lateral, procure por
   **GitHub Copilot** e instale a extensão da GitHub, caso ainda não esteja
   disponível. Siga também as instruções do VS Code para habilitar o chat.
5. **Entre na sua conta:** abra o chat clicando no ícone **Toggle Chat**
   (balão de conversa) na barra superior do VS Code ou usando o atalho
   `Ctrl+Alt+I` no Windows/Linux (`⌃⌘I` no macOS). No chat, clique em
   **Sign in** e entre com sua conta GitHub. Se não tiver uma, crie-a durante o
   processo. É necessário ter acesso ao Copilot; existe um plano gratuito com
   limites de uso para contas elegíveis. Consulte a
   [configuração do Copilot](https://code.visualstudio.com/docs/setup/copilot)
   se precisar de ajuda.
6. **Confira os arquivos de instrução:** mantenha a estrutura de pastas
   extraída. O arquivo `.github/copilot-instructions.md` orienta o Copilot
   sobre quando consultar a skill e indica onde está o `SKILL.md`. Não é
   necessário mover ou copiar a pasta `book-writer`.
7. **Ative o modo agente:** abra o chat clicando em **Toggle Chat** na barra
   superior ou usando `Ctrl+Alt+I` (`⌃⌘I` no macOS). No painel do chat, clique
   no seletor de modo, que pode aparecer como **Ask** ou **Perguntar**, e
   escolha **Agent** ou **Agente**. Esse modo permite que o assistente consulte
   e crie arquivos; revise as permissões e alterações solicitadas antes de
   aceitá-las.
8. **Teste a skill pedindo um diagnóstico do repositório:** no chat, envie:

   ```text
   Execute um diagnóstico do repositório
   ```

   Após a execução, o retorno deverá ser semelhante a este:

   ```text
   Verificação concluída:

   Diagnóstico do repositório: 0 problem(s) found
   Testes: 22 executados, 20 aprovados e 2 ignorados
   Resultado: todos os testes disponíveis passaram
   ```

   Essa pergunta deve acionar o fluxo inicial da skill. Confira a atividade do
   chat para verificar se o Copilot consultou o `SKILL.md`. Se estiver apenas
   testando, não precisa responder às perguntas seguintes nem pedir que crie o
   projeto. Se a skill não for consultada, confirme que
   `.github/copilot-instructions.md` e a pasta `book-writer` estão presentes na
   pasta aberta e tente novamente em uma nova conversa.

Pronto! Peça **“Quero começar um livro”** e converse naturalmente com o
assistente. Guarde seus arquivos locais e faça cópias de segurança do livro.

### 2. Claude Code

O [Claude Code](https://code.claude.com/docs/en/vs-code) também pode ser usado
no VS Code. Depois de baixar e abrir a pasta conforme os passos 1 a 3 acima:

1. Instale a extensão **Claude Code** da Anthropic no VS Code e entre com uma
   conta que tenha acesso ao Claude Code. Consulte os requisitos e custos na
   [documentação oficial](https://code.claude.com/docs/en/quickstart).
2. Crie `.claude/skills` na pasta aberta e copie a pasta inteira `book-writer`
   para dentro dela. O arquivo ficará em `.claude/skills/book-writer/SKILL.md`.
3. Abra uma nova conversa no Claude Code e repita o teste de leitura acima,
   verificando a atividade do agente. Depois, peça para começar seu livro.

### 3. Codex com Skills CLI

Como alternativa, instale esta versão da skill usando o Skills CLI. Essa opção
usa o terminal e requer [Node.js](https://nodejs.org/):

```bash
npx skills add https://github.com/flaviobeck/book-writer-skill-ptbr --skill book-writer
```

Selecione o Codex quando o instalador oferecer a escolha do agente.

Para atualizar, use o comando de atualização do Skills CLI:

```bash
npx skills update book-writer
```

Converse com a skill e escreva seu livro em português brasileiro. Variedades
regionais e trechos em outros idiomas podem fazer parte da narrativa.

## Comece um livro

Peça, por exemplo:

```text
Quero começar um livro.
Escreva um livro infantil rimado sobre um dragão tímido para crianças de 4 a 6 anos.
Tenho algumas anotações; leia ./anotacoes.md.
```

A assistente conduz a criação do projeto e pode pular perguntas quando você
preferir. Ela cria a memória do livro com os nomes em português definidos para
este fork. Cada repositório/workspace corresponde a um livro, criado
automaticamente em `Livro/` na raiz; não é necessário escolher o caminho. A
pasta `Livro/` fica fora do versionamento.

Para uma obra derivada, `Livro/` contém apenas o livro em desenvolvimento e
`Obra_de_Referencia/` guarda uma cópia da obra original para consulta. Neste
repositório, as duas pastas ficam fora do versionamento.

## O que a skill oferece

- **Memória persistente:** registra personagens, trama, mundo, estilo e progresso.
- **Planejamento:** ajuda com estrutura, planos de capítulos, fichas de cena e arcos.
- **Escrita e revisão:** trabalha com ficção, não ficção, história, divulgação científica e livros infantis.
- **Literatura cristã:** apoia projetos de teologia, estudo bíblico, biografia, testemunho, história real e ficção cristã.
- **Continuidade:** compara capítulos com o registro de fatos e sinaliza pontos para revisão.
- **Produção:** compila capítulos e exporta para Word e EPUB.
- **Pesquisa:** baixa transcrições de vídeos do YouTube em português a partir da URL.
- **Criação visual e publicação:** ajuda a planejar e criar ilustrações e
  capas, além de preparar sinopse, texto de contracapa e carta de apresentação.

## Exemplos de pedidos

| Pedido | O que acontece |
|---|---|
| `Vamos começar um livro` | Inicia a conversa de planejamento |
| `Escreva o capítulo 3` | Consulta a memória e redige o capítulo |
| `Planeje o capítulo 3` | Cria o plano do capítulo |
| `Revise o capítulo 2` | Faz uma revisão estruturada e preserva o texto original |
| `Verifique a continuidade` | Examina relações entre capítulos e memória |
| `Exporte o livro` | Compila e exporta os formatos solicitados |
| `Baixe a transcrição deste vídeo: <URL>` | Salva a transcrição em `Livro/Pesquisa/Transcricoes/` |

## Estrutura do projeto

```text
Livro/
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

Para baixar transcrições do YouTube, é necessária a biblioteca opcional
`youtube-transcript-api` (`python -m pip install youtube-transcript-api`).
O vídeo precisa ter legendas disponíveis em português. As transcrições são
salvas em `Livro/Pesquisa/Transcricoes/` com o nome do canal e o título; arquivos
existentes não são sobrescritos. A disponibilidade depende do YouTube e da rede.
As mensagens de erro são explicadas em português; detalhes técnicos de
dependências externas podem aparecer no idioma original.

A auditoria automática, o perfil de voz e as regras incluídas do Vale identificam
alguns padrões em português, não provam autoria por IA nem substituem revisão.
Perfis de voz da versão anterior precisam ser recriados com uma amostra do
autor. Harper e as verificações de continuidade também têm limitações;
avalie os resultados em contexto. A exportação EPUB usa o campo `Idioma` do
projeto ou `pt-BR` quando ele não está preenchido.

## Documentação

[Guia de uso](./docs/GUIA_DE_USO.md) · [Recursos](./docs/RECURSOS.md) ·
[Histórico do fork](./.ptbr-customizacoes/CHANGELOG.md) ·
[Histórico da origem](./CHANGELOG.md) ·
[Créditos](./book-writer/THIRD_PARTY_NOTICES.md)

---

<div align="center">
<sub>Licença MIT · Fork em português brasileiro de Book Writer.</sub>
</div>

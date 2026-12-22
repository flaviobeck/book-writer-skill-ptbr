# Guia de uso

Você não precisa memorizar comandos: converse naturalmente com a skill em
português. Este guia apresenta os fluxos mais comuns e os limites das
ferramentas incluídas.

## Início rápido

```text
Quero começar um livro.
```

Em um projeto novo pelo fluxo normal, antes das perguntas, a assistente
apresenta uma visão geral das etapas até a montagem do manuscrito, incluindo a
criação visual opcional. Depois, pergunta uma coisa por vez; você pode pular
perguntas ou compartilhar anotações e rascunhos para evitar repeti-las. Se o
projeto já estiver inicializado ou você pedir para começar sem perguntas, esse
panorama é dispensado.

O caminho geral é conhecer a proposta, planejar a estrutura e os capítulos,
escrever em sequência, revisar e conferir a continuidade. Se quiser, também
podemos planejar e criar ilustrações e a capa. Ao final, você pode pedir para
reunir o texto em `Manuscrito/LIVRO_COMPILADO.md` e, se desejar, exportá-lo
para Word ou EPUB. As etapas se adaptam ao tipo de livro.

Para iniciar sem perguntas, diga:

```text
Inicialize o projeto agora; vou preencher os detalhes depois.
```

## Planejamento inicial

Durante a conversa, você pode definir gênero, premissa, personagens, estilo
e extensão. O livro é escrito em português brasileiro; você pode indicar
variedades regionais ou trechos em outros idiomas para a narrativa.

Cada repositório/workspace corresponde a um livro. O projeto é criado
automaticamente em `Livro/`, na raiz do repositório aberto (ou do workspace,
se não houver repositório), sem perguntar onde salvar. Se `Livro/` já contiver
um projeto, a assistente preserva seus arquivos em vez de criar outro ou
sobrescrevê-los.

Para uma obra derivada, a obra em desenvolvimento continua em `Livro/`; uma
cópia da obra original fica em `Obra_de_Referencia/`, na raiz do workspace.
A referência não é alterada automaticamente. Se a origem ainda não estiver
disponível, informe seus arquivos antes de inicializar a derivada.

Depois da inicialização, o projeto inclui a memória persistente e pastas para
capítulos, planejamento, pesquisa, revisões e manuscrito. A estrutura básica é:

```text
Livro/
├── Capitulos/
├── Ilustracoes/
├── Planejamento/
│   └── Capitulos/
├── Pesquisa/
├── Revisoes/
├── Manuscrito/
└── Memoria_do_Livro/
    ├── Essencial/
    ├── Estilo/
    └── Producao/
```

Os projetos são criados com os nomes em português deste fork. Projetos da
versão original não são migrados nem reconhecidos.

## Escrever e planejar

Peça o trabalho diretamente:

```text
Escreva o plano do capítulo 3.
Escreva o capítulo 3 com uma conversa tensa entre as protagonistas.
Crie uma ficha de cena para o confronto no final do capítulo.
```

A assistente consulta os arquivos relevantes da memória, respeita a voz do
autor e atualiza o contexto do livro quando apropriado. Para capítulos, usa
nomes como `Capitulos/Capitulo03.md`; planos ficam em
`Planejamento/Capitulos/Capitulo03_Plano.md`.

Para livros infantis, rimas, ritmo e vocabulário são avaliados de acordo com a
faixa etária. Em ficção histórica, diferencie fatos conhecidos de elementos
inventados e registre dúvidas para pesquisa.

## Revisar sem perder o original

Você pode pedir uma revisão completa ou um foco específico:

| Pedido | Foco |
|---|---|
| `Revise o capítulo 3` | Linguagem, emoção, diálogo, ritmo e continuidade |
| `Revise os diálogos do capítulo 3` | Vozes distintas, subtexto e naturalidade |
| `Faça uma revisão sensorial do capítulo 4` | Detalhes sensoriais pertinentes à cena |
| `Revise o ritmo do capítulo 5` | Progressão, tensão e transições |
| `Faça uma leitura crítica sem consultar o plano` | Reação de leitor sem conhecimento prévio do projeto |

Antes de substituir um capítulo, a skill deve preservar uma cópia em
`Revisoes/`. Ela deve explicar as mudanças, sem acrescentar fatos ou alterar a
intenção do autor silenciosamente. Você decide se aceita as sugestões.

## Atualizar a memória

Depois de concluir um capítulo, diga:

```text
Atualize a memória do livro depois do capítulo 5.
```

A atualização pode registrar mudanças nos personagens e no mundo, fatos de
continuidade, progresso e decisões recentes em `Memoria_do_Livro/Essencial/`.
O `contexto_atual.md` indica quais arquivos foram atualizados e o estado atual
do projeto.

## Pesquisa pendente

Marque no texto qualquer informação que precise de verificação:

```text
[PESQUISA NECESSARIA: confirmar a data deste acontecimento]
```

Registre também a pendência em `Pesquisa/controle_de_pesquisa.md`. A exportação
final interrompe o processo enquanto houver marcadores em aberto. Para gerar
uma cópia de revisão que os preserve, use a opção `--draft`.

## Verificações e ferramentas

Os scripts são opcionais para quem conversa com a assistente, mas podem ser
executados na raiz do projeto. No Windows, use PowerShell:

```powershell
python Memoria_do_Livro\Producao\Scripts\book.py check
python Memoria_do_Livro\Producao\Scripts\book.py continuity
python Memoria_do_Livro\Producao\Scripts\book.py audit 3
python Memoria_do_Livro\Producao\Scripts\book.py doctor
```

Use `py` no lugar de `python` se essa for a instalação disponível. O comando
`check` executa a auditoria de prosa, a verificação de continuidade e a busca
por pesquisa pendente. `audit` apenas relata padrões; não altera capítulos.

Python 3.8 ou superior é necessário para esses comandos. A exportação também
precisa do Pandoc. Vale, Harper e EPUBCheck são opcionais; consulte
`Memoria_do_Livro/Producao/LEIA-ME.md` para detalhes.

**Limitações:** a auditoria, as métricas de voz e as regras incluídas do Vale
examinam apenas alguns padrões em português; seus alertas não são erros,
correção gramatical nem prova de autoria por IA. Perfis de voz anteriores
precisam ser recriados com uma amostra do autor. O Harper pode não oferecer
suporte adequado ao português. A continuidade automatizada depende dos dados registrados e
pode não detectar todas as nuances de nomes, atributos ou cronologia. Leia os
resultados em contexto e peça uma revisão editorial quando necessário.

## Compilar e exportar

Os nomes dos arquivos são reconhecidos pelo número, independentemente da ordem
de criação. Um fluxo comum no Windows:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File Memoria_do_Livro\Producao\Scripts\combine_chapters.ps1
Memoria_do_Livro\Producao\Scripts\generate_docx.bat --no-open
python Memoria_do_Livro\Producao\Scripts\book.py export epub
```

A montagem cria `Manuscrito/LIVRO_COMPILADO.md`. As exportações finais criam
`Manuscrito/LIVRO.docx` e `Manuscrito/LIVRO.epub`; cópias de revisão usam
`LIVRO_RASCUNHO`. Marcadores de pesquisa pendente bloqueiam a exportação final,
mas podem ser mantidos em um rascunho. Um EPUB recebe o idioma informado em
`Memoria_do_Livro/Essencial/resumo_do_projeto.md`; sem essa informação, usa
`pt-BR`.

Os scripts mantêm os arquivos finais anteriores se uma conversão falhar.
Consulte [Produção](../book-writer/assets/book-memory-bank/Producao/LEIA-ME.md)
para comandos e arquivos opcionais.

## Outros pedidos úteis

```text
Crie um perfil para a personagem principal.
Planeje o ritmo do livro.
Registre o feedback dos leitores beta.
Escreva uma sinopse para apresentar a editoras.
Prepare um texto curto para a contracapa.
Crie instruções para a capa do livro.
```

Veja a [lista de recursos](./RECURSOS.md) para mais exemplos.

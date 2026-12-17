# Naturalidade e voz na escrita

Use este guia ao escrever, revisar ou quando o autor pedir uma prosa mais
natural. O objetivo é melhorar o texto sem apagar sua voz. Não prometa que ele
passará por detectores de IA nem use esta revisão para ocultar o uso de IA de
uma editora.

## Princípios

1. **A história vem antes da escolha de palavras.** Examine estrutura,
   personagens e conflitos antes de procurar padrões na prosa. O estudo
   [StoryScope](https://arxiv.org/abs/2604.03136v1) discute escolhas narrativas,
   mas não fornece um veredito sobre a autoria de um texto.
2. **Leia padrões em contexto.** Uma ocorrência isolada de uma expressão ou
   construção não é um problema por si só; verifique repetição e efeito.
3. **A voz do autor é a referência.** Preserve suas escolhas de vocabulário,
   pontuação, ritmo e variedades de fala.
4. **Evite corrigir em excesso.** Não transforme todas as frases no mesmo
   formato nem substitua uma repetição por outra.
5. **Não dê veredictos de autoria.** Descreva o trecho e o efeito observado;
   detectores podem apontar textos humanos incorretamente.

## Travessões e diálogos

O travessão pode introduzir falas e destacar incisos na narração, de acordo
com `references/punctuation_guide.md` e as preferências do autor. Não remova
travessões apenas por serem travessões e não substitua automaticamente a
pontuação do autor.

## Fluxo de revisão

1. **Conheça a voz.** Se houver uma amostra escrita pelo autor, leia-a em
   contexto; nunca use como amostra um texto produzido pela IA.
2. **Examine o planejamento** com as perguntas sobre a história abaixo.
3. **Escreva com orientação positiva.** Considere o guia de estilo, a voz do
   personagem, seu objetivo e o conflito da cena.
4. **Revise em contexto.** Para português, não dependa de `book.py audit` nem
   das métricas de `book.py voice`: as regras atuais foram calibradas para
   inglês e não reconhecem adequadamente diálogos iniciados por travessão.
   Para inglês, essas ferramentas podem auxiliar; leia cada resultado.
5. **Revise com cuidado.** Faça uma cópia antes de alterar um capítulo,
   preserve a intenção do autor e apresente as mudanças.
6. **Leia novamente.** Confira se a revisão não criou outro padrão excessivo.
7. **Ofereça uma leitura crítica** de capítulos importantes, seguindo
   `references/cold_reader.md`.

Se uma cena apresentar problemas em muitas frentes, proponha reescrevê-la a
partir do planejamento em vez de acumular remendos; peça aprovação ao autor.

## O que observar

Avalie se há explicações desnecessárias de subtexto ou de temas, descrições
corporais repetidas, encerramentos que explicam a cena depois de concluída,
comparações pouco claras, comentários de assistente ou planejamento deixados
no texto, e conflitos resolvidos depressa demais. Preserve ocorrências que
tenham função narrativa ou façam parte da voz do autor.

Observe também repetições de palavras, construções, inícios de frases e
reações físicas. Não considere uma palavra, uma lista de três itens ou um
diálogo direto um defeito por regra. Em literatura infantil, repetições e
refrões podem ser importantes para o ritmo e a leitura em voz alta.

## O que preservar

- Emoções nomeadas de forma simples quando isso servir à cena.
- Frases incompletas e formas coloquiais intencionais, especialmente em falas.
- Digressões, ironia, ambiguidade e variações de ritmo.
- Nomes, lugares e outras referências escolhidas pelo autor.
- Passagens fortes que não precisam de alteração.

Na revisão, evite excesso de frases fragmentadas, detalhes sem função, erros
inseridos para parecer humano, troca mecânica de sinais e vozes de personagens
uniformizadas.

## Perguntas sobre a história

Considere gênero e intenção do autor; estas perguntas não são exigências:

1. Há ao menos uma trama secundária com objetivo, virada e desfecho próprios?
2. O protagonista faz alguma escolha moralmente comprometedora que não é
   imediatamente perdoada?
3. Algum problema importante é resolvido por alguém ou algo além do protagonista?
4. Alguma relação, consequência ou trama permanece em aberto?
5. Há mudança temporal, passagem não linear ou documento na narrativa?
6. O clímax ocorre perto do final, por volta de 80% a 90% do livro?
7. Os obstáculos aumentam, inclusive no último quarto?
8. Algumas cenas terminam mal, sem consolo imediato?
9. Os capítulos variam em extensão, forma e encerramento?
10. O epílogo, se houver, acrescenta algo novo?
11. As vozes dos personagens de ponto de vista são reconhecíveis sem seus nomes?
12. Os nomes combinam com a cultura e a época do cenário?

Se três ou mais respostas forem negativas, converse com o autor sobre o
planejamento antes de escrever. Essas perguntas são sugestões, não regras:
gênero e intenção do autor prevalecem. Nunca altere decisões da história sem
sua aprovação.

## Não ficção e livros infantis

- **Não ficção:** priorize fatos verificáveis e fontes identificadas; não
  invente estatísticas, citações ou depoimentos.
- **Livros infantis:** respeite refrões, repetição e ritmo próprios do gênero;
  siga também `references/childrens_book_craft.md`.

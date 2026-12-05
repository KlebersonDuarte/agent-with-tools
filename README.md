# AI Agent with Tools

Um agente que recebe uma missão em texto, decide sozinho qual ferramenta
usar entre as que tem disponíveis, executa, e guarda tudo na memória. É a
mesma estrutura por trás de agentes de IA modernos baseados em LLM (o tipo
"agente com ferramentas", como os que usam function calling) — só que aqui
quem decide qual ferramenta chamar é uma regra simples de texto, no lugar
de um modelo de linguagem.

## Estrutura

```text
agent-with-tools/
├── main.py     # missões de exemplo + modo interativo
├── agent.py    # Memory (histórico) e Agent (planeja, executa, registra)
├── tools.py    # as ferramentas: calculadora segura, busca, notas
└── README.md
```

## Executar

```bash
python main.py
```

Depois das missões de exemplo, o programa entra em modo interativo — digite
suas próprias missões ou `sair` para encerrar.

## Ferramentas disponíveis

| Comando            | Ferramenta   | Exemplo                          |
| ------------------- | ------------ | --------------------------------- |
| `calcule <expr>`    | calculadora  | `calcule 15 * 8 + 20`            |
| `pesquise <termo>`  | busca        | `pesquise rede neural`           |
| `anote <texto>`     | notas        | `anote estudar backpropagation`  |

## O ciclo do agente

```text
missão (texto)
     ↓
plan()   → decide qual ferramenta usar, olhando o prefixo do texto
     ↓
run()    → executa a ferramenta escolhida
     ↓
memory   → registra ferramenta + argumento + resultado
```

Isso é planejamento + execução + memória — os mesmos três pilares do projeto
**Autonomous Agent**, aplicados a "escolher uma ferramenta" em vez de
"escolher para onde andar".

## A calculadora é "segura" de propósito

Em vez de usar `eval()` diretamente (que executaria **qualquer** código
Python, incluindo coisas perigosas como acessar arquivos ou o sistema),
`tools.py` percorre manualmente a árvore sintática (AST) da expressão e só
aceita números e um conjunto pequeno de operações (`+ - * / **`). Qualquer
outra coisa — uma chamada de função, um nome de variável — é rejeitada.
Teste você mesmo no modo interativo:

```text
> calcule __import__('os').system('echo teste')
calculator -> Erro: expressão não permitida perto de: ...
```

Esse padrão (percorrer uma AST com uma lista de permissões, em vez de
confiar em `eval`/`exec` crus) é uma técnica real, usada sempre que um
programa precisa avaliar uma expressão vinda de uma fonte não confiável.

## Limitações propositais

- A "busca" usa uma base de conhecimento minúscula e fixa no código — em
  vez de fazer buscas na internet como uma IA real faria, é apenas um
  placeholder pro conceito de "ferramenta de busca".
- Quem decide qual ferramenta usar é uma regra de prefixo (`if
  mission.startswith(...)`), não um modelo de linguagem interpretando a
  intenção. Trocar isso por um LLM de verdade é exatamente o próximo passo
  da trilha — veja abaixo.

## Depois deste projeto

Essa mesma estrutura (planejar → executar → lembrar) é a base de agentes de
IA de verdade — a diferença é trocar `plan()` por uma chamada a um LLM que
decide, olhando a missão em linguagem natural livre (não só um prefixo
fixo), qual ferramenta faz sentido usar. Some isso a um LLM capaz de gerar
texto (que é o assunto do projeto **Generative AI from Scratch**) e você tem
os dois pilares de um agente de IA moderno.

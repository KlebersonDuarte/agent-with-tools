"""
O agente: recebe uma missão em texto, decide qual ferramenta usar, executa,
e guarda tudo na memória.

É a mesma estrutura de qualquer agente de IA moderno baseado em LLM (o tipo
"agente com ferramentas"): a diferença é que aqui quem decide qual
ferramenta chamar é uma regra simples sobre o prefixo do texto, enquanto num
agente real essa decisão é feita por um modelo de linguagem interpretando a
missão e "escolhendo" entre as ferramentas disponíveis — o princípio
(perceber a missão, planejar qual ferramenta usar, executar, registrar o
resultado) é exatamente o mesmo.
"""

from tools import Tools

TOOL_CALCULATOR = "calculator"
TOOL_SEARCH = "search"
TOOL_NOTE = "note"

# Prefixo em linguagem natural -> qual ferramenta ele aciona.
COMMAND_PREFIXES = {
    "calcule ": TOOL_CALCULATOR,
    "pesquise ": TOOL_SEARCH,
    "anote ": TOOL_NOTE,
}


class Memory:
    """Histórico de tudo que o agente já fez — cada entrada guarda a
    ferramenta usada, o argumento e o resultado."""

    def __init__(self):
        self.events = []

    def add(self, tool, argument, result):
        self.events.append({"tool": tool, "argument": argument, "result": result})

    def summary(self):
        return [
            f"{e['tool']}({e['argument']!r}) -> {e['result']}" for e in self.events
        ]


class Agent:
    def __init__(self):
        self.tools = Tools()
        self.memory = Memory()

    def plan(self, mission):
        """Decide qual ferramenta usar e qual argumento passar a ela, só
        olhando o prefixo da missão. Retorna (ferramenta, argumento) ou
        (None, None) se não reconhecer o comando."""
        lowered = mission.lower()
        for prefix, tool in COMMAND_PREFIXES.items():
            if lowered.startswith(prefix):
                return tool, mission[len(prefix):]
        return None, None

    def run(self, mission):
        """Executa uma missão completa: planejar -> executar -> lembrar."""
        tool, argument = self.plan(mission)

        if tool is None:
            print(
                f"Não entendi a missão: {mission!r}. "
                "Use 'calcule ...', 'pesquise ...' ou 'anote ...'."
            )
            return None

        if tool == TOOL_CALCULATOR:
            try:
                result = self.tools.calculator(argument)
            except (ValueError, SyntaxError, ZeroDivisionError) as error:
                result = f"Erro: {error}"
        elif tool == TOOL_SEARCH:
            result = self.tools.search(argument)
        else:
            result = self.tools.note(argument)

        self.memory.add(tool, argument, result)
        print(f"{tool} -> {result}")
        return result

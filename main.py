"""
Demonstração de um agente de IA simples com ferramentas: recebe uma missão
em texto, decide sozinho qual ferramenta usar (calculadora, busca ou
bloco de notas), executa, e guarda tudo na memória.

Execute com:
    python main.py

Depois das missões de exemplo, entra num modo interativo — digite suas
próprias missões (ex: "calcule 9 * 9", "pesquise machine learning",
"anote revisar mutação") ou "sair" para encerrar.
"""

from agent import Agent

EXAMPLE_MISSIONS = [
    "calcule 15 * 8 + 20",
    "pesquise rede neural",
    "anote estudar backpropagation",
    "calcule 10 / 0",
]


def run_examples(agent):
    print("Missões de exemplo:\n")
    for mission in EXAMPLE_MISSIONS:
        agent.run(mission)

    print("\nMemória completa do agente:")
    for line in agent.memory.summary():
        print(" ", line)


def run_interactive(agent):
    print(
        "\nAgora é sua vez — digite uma missão "
        "('calcule ...', 'pesquise ...', 'anote ...') ou 'sair':\n"
    )
    while True:
        try:
            mission = input("> ").strip()
        except EOFError:
            break

        if mission.lower() in ("sair", "exit", "quit"):
            break
        if mission:
            agent.run(mission)


def main():
    agent = Agent()
    run_examples(agent)
    run_interactive(agent)


if __name__ == "__main__":
    main()

"""
As "ferramentas" que o agente sabe usar. Cada uma é só uma função comum —
o que torna isso um "agente de IA" é a camada em agent.py que decide QUAL
ferramenta usar para cada missão, não as ferramentas em si.
"""

import ast
import operator

# Só os operadores explicitamente permitidos — qualquer outra coisa na
# expressão (chamada de função, nome de variável, atributo, etc.) é
# rejeitada. Isso é bem mais seguro que usar eval() diretamente, que
# executaria QUALQUER código Python, incluindo coisas perigosas como
# importar módulos ou acessar o sistema de arquivos.
SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}

KNOWLEDGE_BASE = {
    "rede neural": "Rede neural usa neurônios, pesos e biases.",
    "q learning": "Q-Learning aprende valores de ações em estados.",
    "agente": "Um agente observa, decide, age e recebe feedback.",
    "machine learning": "Machine learning aprende padrões a partir de exemplos.",
    "genetico": "Algoritmos genéticos evoluem soluções por seleção, cruzamento e mutação.",
}


def _evaluate_node(node):
    """Percorre a árvore sintática (AST) de uma expressão, calculando o
    resultado só se cada nó encontrado for de um tipo permitido. Qualquer
    outra coisa (uma chamada de função, um nome de variável...) cai no
    `raise` no final — essa é a parte que faz isso ser seguro."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_evaluate_node(node.operand)

    if isinstance(node, ast.BinOp) and type(node.op) in SAFE_OPERATORS:
        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)
        return SAFE_OPERATORS[type(node.op)](left, right)

    raise ValueError(f"expressão não permitida perto de: {ast.dump(node)}")


class Tools:
    def calculator(self, expression):
        """Avalia uma expressão matemática simples com segurança."""
        tree = ast.parse(expression, mode="eval")
        return _evaluate_node(tree.body)

    def search(self, query):
        """Busca por palavras-chave numa pequena base de conhecimento
        local (sem internet — aqui é um placeholder para o que, num agente
        real, seria uma busca na web ou um RAG sobre documentos)."""
        words = query.lower().split()
        results = [
            answer
            for topic, answer in KNOWLEDGE_BASE.items()
            if any(word in topic for word in words)
        ]
        return results or ["Nenhum resultado encontrado."]

    def note(self, text):
        return f"Nota salva: {text}"

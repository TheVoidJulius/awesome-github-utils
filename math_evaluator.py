"""Safe arithmetic expression evaluator using Python AST."""
import ast
import operator
import argparse

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}

def safe_eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp):
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        return OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp):
        return OPERATORS[type(node.op)](safe_eval(node.operand))
    raise ValueError("Unsupported operation or expression")

def evaluate(expr: str) -> float:
    tree = ast.parse(expr, mode="eval")
    return safe_eval(tree.body)

def main():
    parser = argparse.ArgumentParser(description="Evaluate mathematical expressions safely.")
    parser.add_argument("expression", help="Expression to evaluate (e.g. '3 + 4 * 2')")
    args = parser.parse_args()
    print(evaluate(args.expression))

if __name__ == "__main__":
    main()

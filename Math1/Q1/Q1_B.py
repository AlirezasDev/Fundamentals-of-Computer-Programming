import numpy as np
import matplotlib.pyplot as plt


SAFE_MATH_ENV = {
    "sin": np.sin,
    "cos": np.cos,
    "tan": np.tan,
    "arcsin": np.arcsin,
    "arccos": np.arccos,
    "arctan": np.arctan,
    "sinh": np.sinh,
    "cosh": np.cosh,
    "tanh": np.tanh,
    "exp": np.exp,
    "log": np.log,
    "log10": np.log10,
    "sqrt": np.sqrt,
    "abs": np.abs,
    "pi": np.pi,
    "e": np.e,
}


def evaluate_expression(expr: str, x: np.ndarray) -> np.ndarray:
    normalized = expr.replace("^", "**")
    env = dict(SAFE_MATH_ENV)
    env["x"] = x
    y = eval(normalized, {"__builtins__": {}}, env)
    if np.isscalar(y):
        return np.full_like(x, float(y), dtype=float)
    return y


def main():
    count = int(input("Function Count? ").strip())
    start = float(input("Start Point: ").strip())
    end = float(input("End Point: ").strip())

    functions = []
    for i in range(1, count + 1):
        functions.append(input(f"Function {i}: ").strip())

    x = np.linspace(start, end, 1000)
    plt.figure()
    for expr in functions:
        y = evaluate_expression(expr, x)
        plt.plot(x, y, label=expr)

    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()

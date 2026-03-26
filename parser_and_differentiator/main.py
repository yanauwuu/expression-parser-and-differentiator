from symbolic.parser import parse
from symbolic.algebra import derive
import sys
def main():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    if len(lines) == 0:
        raise ValueError('empty inp')
    expr_str = lines[0]
    if len(lines) == 1:
        var = "x"
        order = 1
    elif len(lines) == 2:
        var = lines[1]
        order = 1
    elif len(lines) == 3:
        var = lines[1]
        order = int(lines[2])
    else:
        raise ValueError("more input")
    expr = parse(expr_str)
    print(derive(expr, var, order))
if __name__ == "__main__":
    main()

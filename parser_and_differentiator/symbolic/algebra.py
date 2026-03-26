from symbolic.classes import *

def differentiation(expression, var):
    if isinstance(expression, Num):
        return Num(0)

    if isinstance(expression, EConst):
        return Num(0)

    if isinstance(expression, Var):
        return Num(1 if expression.name == var else 0)

    if isinstance(expression, Add):
        return Add(differentiation(expression.left, var),
                   differentiation(expression.right, var))

    if isinstance(expression, Mult):
        return Add(Mult(differentiation(expression.left, var), expression.right),
            Mult(expression.left, differentiation(expression.right, var)))
    if isinstance(expression, Sub):
        return Sub(differentiation(expression.left, var),
                   differentiation(expression.right, var))

    if isinstance(expression, Pow):
        if isinstance(expression.exp, Num):
            return Mult(Mult(Num(expression.exp.value),
                             Pow(expression.base, Num(expression.exp.value - 1))),
                        differentiation(expression.base, var))
        return Mult(Pow(expression.base, expression.exp),
            Add(Mult(differentiation(expression.exp, var), Ln(expression.base)),
                Div(Mult(expression.exp, differentiation(expression.base, var)),
                    expression.base)))


    if isinstance(expression, Div):
        return Div( Sub(Mult(differentiation(expression.left, var), expression.right),
            Mult(expression.left, differentiation(expression.right, var))),
            Pow(expression.right, Num(2)))

    if isinstance(expression, Sin):
        return Mult(Cos(expression.arg),
            differentiation(expression.arg, var))

    if isinstance(expression, Cos):
        return Mult(Mult(Num(-1), Sin(expression.arg)),
            differentiation(expression.arg, var))

    if isinstance(expression, Tan):
        return Mult(Div(Num(1), Pow(Cos(expression.arg), Num(2))),
            differentiation(expression.arg, var))

    if isinstance(expression, Cot):
        return Mult(Mult(Num(-1), Div(Num(1), Pow(Sin(expression.arg), Num(2)))),
            differentiation(expression.arg, var))

    if isinstance(expression, Sinh):
        return Mult(Cosh(expression.arg),
            differentiation(expression.arg, var))

    if isinstance(expression, Cosh):
        return Mult(Sinh(expression.arg),
            differentiation(expression.arg, var))

    if isinstance(expression, Tanh):
        return Mult(Div(Num(1), Pow(Cosh(expression.arg), Num(2))),
            differentiation(expression.arg, var))

    if isinstance(expression, Coth):
        return Mult(Mult(Num(-1), Div(Num(1), Pow(Sinh(expression.arg), Num(2)))),
            differentiation(expression.arg, var))

    if isinstance(expression, Exp):
        return Mult(Exp(expression.arg),
            differentiation(expression.arg, var))

    if isinstance(expression, Ln):
        return Div(differentiation(expression.arg, var),
            expression.arg)
    if isinstance(expression, Log):
        a = expression.arg
        b = expression.base
        return Div(Sub(Mult(Div(differentiation(a, var), a),
                    Ln(b)),
                Mult(Ln(a),
                     Div(differentiation(b, var), b))),
                   Pow(Ln(b), Num(2)))
    return expression

def moving_garbage(expression):
    if isinstance(expression, Num):
        return expression

    if isinstance(expression, Var):
        return expression

    if isinstance(expression, EConst):
        return expression

    if isinstance(expression, Add):
        left = moving_garbage(expression.left)
        right = moving_garbage(expression.right)

        if isinstance(left, Num) and left.value == 0:
            return right

        if isinstance(right, Num) and right.value == 0:
            return left

        if isinstance(left, Num) and isinstance(right, Num):
            return Num(left.value + right.value)

        return Add(left, right)

    if isinstance(expression, Sub):
        left = moving_garbage(expression.left)
        right = moving_garbage(expression.right)

        if isinstance(right, Num) and right.value == 0:
            return left

        if isinstance(left, Num) and isinstance(right, Num):
            return Num(left.value - right.value)

        if repr(left) == repr(right):
            return Num(0)
        if isinstance(right, Add):
            if repr(left) == repr(right.left) and isinstance(right.right, Num):
                return Num(-right.right.value)
            if repr(left) == repr(right.right) and isinstance(right.left, Num):
                return Num(-right.left.value)

        return Sub(left, right)

    if isinstance(expression, Mult):
        left = moving_garbage(expression.left)
        right = moving_garbage(expression.right)

        if isinstance(left, Num) and left.value == 0:
            return Num(0)

        if isinstance(right, Num) and right.value == 0:
            return Num(0)

        if isinstance(left, Num) and left.value == 1:
            return right

        if isinstance(right, Num) and right.value == 1:
            return left

        if isinstance(left, Num) and isinstance(right, Num):
            return Num(left.value * right.value)

        if isinstance(left, Num) and isinstance(right, Mult) and isinstance(right.left, Num):
            return Mult(Num(left.value * right.left.value), right.right)

        if isinstance(right, Num) and isinstance(left, Mult) and isinstance(left.left, Num):
            return Mult(Num(right.value * left.left.value), left.right)

        return Mult(left, right)

    if isinstance(expression, Div):
        left = moving_garbage(expression.left)
        right = moving_garbage(expression.right)

        if isinstance(left, Num) and left.value == 0:
            return Num(0)

        if isinstance(right, Num) and right.value == 1:
            return left

        if isinstance(left, Num) and isinstance(right, Num):
            return Num(left.value / right.value)

        if repr(left) == repr(right) and not (isinstance(left, Num) and left.value == 0):
            return Num(1)

        return Div(left, right)

    if isinstance(expression, Pow):
        base = moving_garbage(expression.base)
        exp = moving_garbage(expression.exp)

        if isinstance(exp, Num) and exp.value == 1:
            return base

        if isinstance(base, Num) and base.value == 1:
            return Num(1)

        if isinstance(exp, Num) and exp.value == 0:
            return Num(1)

        if isinstance(base, Num) and base.value == 0:
            return Num(0)

        if isinstance(base, Num) and isinstance(exp, Num):
            return Num(base.value ** exp.value)

        return Pow(base, exp)

    if isinstance(expression, Sin):
        return Sin(moving_garbage(expression.arg))

    if isinstance(expression, Cos):
        return Cos(moving_garbage(expression.arg))

    if isinstance(expression, Tan):
        return Tan(moving_garbage(expression.arg))

    if isinstance(expression, Cot):
        return Cot(moving_garbage(expression.arg))

    if isinstance(expression, Sinh):
        return Sinh(moving_garbage(expression.arg))

    if isinstance(expression, Cosh):
        return Cosh(moving_garbage(expression.arg))

    if isinstance(expression, Tanh):
        return Tanh(moving_garbage(expression.arg))

    if isinstance(expression, Coth):
        return Coth(moving_garbage(expression.arg))

    if isinstance(expression, Exp):
        return Exp(moving_garbage(expression.arg))

    if isinstance(expression, Ln):
        return Ln(moving_garbage(expression.arg))

    if isinstance(expression, Log):
        return Log(moving_garbage(expression.base),moving_garbage(expression.arg))

    return expression

def re_moving_garbage(expression):
    before = None
    now = expression

    while repr(before) != repr(now):
        before = now
        now = moving_garbage(now)
    return now

def priority(expression):
    if isinstance(expression, (Num, Var, EConst, Sin, Cos, Tan, Cot,
                               Sinh, Cosh, Tanh, Coth, Ln, Exp, Log)):
        return 4
    if isinstance(expression, Pow):
        return 3
    if isinstance(expression, (Mult, Div)):
        return 2
    if isinstance(expression, (Add, Sub)):
        return 1

    return 0

def if_brackets(a, b):
    text = form(a)
    if priority(a) < priority(b):
        return f"({text})"
    return text


def form(expression):

    if isinstance(expression, Num):
        return str(expression.value)

    if isinstance(expression, Var):
        return expression.name

    if isinstance(expression, EConst):
        return "e"

    if isinstance(expression, Add):
        left = if_brackets(expression.left, expression)
        right = if_brackets(expression.right, expression)
        return f"{left} + {right}"

    if isinstance(expression, Sub):
        left = if_brackets(expression.left, expression)
        right = if_brackets(expression.right, expression)
        return f"{left} - {right}"

    if isinstance(expression, Mult):
        left = if_brackets(expression.left, expression)
        right = if_brackets(expression.right, expression)
        if isinstance(expression.left, Num) and isinstance(expression.right, Num):
            return f"{left}\\cdot{right}"

        return f"{left}{right}"

    if isinstance(expression, Div):
        return f"\\frac{{{form(expression.left)}}}{{{form(expression.right)}}}"

    if isinstance(expression, Pow):
        base = if_brackets(expression.base, expression)
        exp = form(expression.exp)
        return f"{base}^{{{exp}}}"

    if isinstance(expression, Sin):
        return f"\\sin({form(expression.arg)})"

    if isinstance(expression, Cos):
        return f"\\cos({form(expression.arg)})"

    if isinstance(expression, Tan):
        return f"\\tan({form(expression.arg)})"

    if isinstance(expression, Cot):
        return f"\\cot({form(expression.arg)})"

    if isinstance(expression, Sinh):
        return f"\\sinh({form(expression.arg)})"

    if isinstance(expression, Cosh):
        return f"\\cosh({form(expression.arg)})"

    if isinstance(expression, Tanh):
        return f"\\tanh({form(expression.arg)})"

    if isinstance(expression, Coth):
        return f"\\coth({form(expression.arg)})"

    if isinstance(expression, Ln):
        return f"\\ln({form(expression.arg)})"

    if isinstance(expression, Log):
        return f"\\log_{{{form(expression.base)}}}({form(expression.arg)})"

    if isinstance(expression, Exp):
        return f"e^{{{form(expression.arg)}}}"

    return str(expression)



def derive(expression, var, order=1):
    res = expression
    for _ in range(order):
        res = differentiation(res, var)
        res = re_moving_garbage(res)
    return form(res)

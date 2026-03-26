class Expr:
    pass

class Num(Expr):

    def __init__(self, value):
        self.value = value
    def __repr__(self):
        return f"Num({self.value})"

class Var(Expr):

    def __init__(self, name):
        self.name = name
    def __repr__(self):
        return f"Var({self.name})"

class Add(Expr):

    def __init__(self, a, b):
        self.left = a
        self.right = b
    def __repr__(self):
        return f"Add({self.left}, {self.right})"

class Sub(Expr):

    def __init__(self, a, b):
        self.left = a
        self.right = b
    def __repr__(self):
        return f"Sub({self.left}, {self.right})"

class Mult(Expr):

    def __init__(self, a, b):
        self.left = a
        self.right = b
    def __repr__(self):
        return f"Mult({self.left}, {self.right})"

class Div(Expr):

    def __init__(self, a, b):
        self.left = a
        self.right = b
    def __repr__(self):
        return f"Div({self.left}, {self.right})"

class Pow(Expr):

    def __init__(self, base, exp):
        self.base = base
        self.exp = exp
    def __repr__(self):
        return f"Pow({self.base}, {self.exp})"

class Sin(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Sin({self.arg})"

class Cos(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Cos({self.arg})"

class Tan(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Tan({self.arg})"


class Cot(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Cot({self.arg})"


class Sinh(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Sinh({self.arg})"


class Cosh(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Cosh({self.arg})"


class Tanh(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Tanh({self.arg})"


class Coth(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Coth({self.arg})"


class Exp(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Exp({self.arg})"

class EConst(Expr):

    def __repr__(self):
        return "EConst()"


class Ln(Expr):

    def __init__(self, arg):
        self.arg = arg
    def __repr__(self):
        return f"Ln({self.arg})"


class Log(Expr):

    def __init__(self, base, arg):
        self.base = base
        self.arg = arg
    def __repr__(self):
        return f"Log({self.base}, {self.arg})"
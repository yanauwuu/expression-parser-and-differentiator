from symbolic.classes import *

def segment(s):
    segments = []
    i = 0
    while i < len(s):
        symbol = s[i]
        if symbol.isspace():
            i += 1
            continue
        if symbol in "()+*-/^{}_":
            segments.append(symbol)
            i += 1
            continue
        if symbol.isdigit() or symbol == ".":
            start = i
            d = 0
            while i < len(s) and (s[i].isdigit() or s[i] == "."):
                if s[i] == ".":
                    d += 1
                    if d > 1:
                        raise ValueError("incorrect number")
                i += 1
            token = s[start:i]
            if token == ".":
                raise ValueError("incorrect number")
            segments.append(token)
            continue
        if symbol.isalpha():
            segments.append(symbol)
            i += 1
            continue
        if symbol == "\\":
            start = i
            i += 1
            while i < len(s) and s[i].isalpha():
                i += 1
            segments.append(s[start:i])
            continue

        raise ValueError("unexpected symbol")

    return segments

class Parser:
    def __init__(self, segments):
        self.segments = segments
        self.ind = 0

    def using(self):
        if self.ind >= len(self.segments):
            return None
        return self.segments[self.ind]

    def take_and_next(self, expected=None):
        segm = self.using()

        if segm is None:
            raise ValueError("unexpected end of input")

        if expected is not None and segm != expected:
            raise ValueError(f"expected {expected}, got {segm}")

        self.ind += 1
        return segm

    def if_new_fct(self, segm):
        if segm is None:
            return False
        return (segm.isdigit() or segm.isalpha() or segm == "("
                or segm in [r"\sin", r"\cos", r"\tan", r"\cot", r"\sinh", r"\cosh",
                            r"\tanh", r"\coth",r"\ln", r"\exp", r"\log", r"\frac"])

    def parse_order0(self):
        subexpression = self.parse_order1()
        while self.using() is not None and self.using() in "+-":
            next_op = self.take_and_next()
            other_part = self.parse_order1()

            if next_op == "+":
                subexpression = Add(subexpression, other_part)
            else:
                subexpression = Sub(subexpression, other_part)

        return subexpression


    def parse_order1(self):
        subexpression = self.parse_order2()
        while True:
            current = self.using()
            if current is not None and current in "*/":
                next_op = self.take_and_next()
                other_part = self.parse_order2()
                if next_op == "*":
                    subexpression = Mult(subexpression, other_part)
                else:
                    subexpression = Div(subexpression, other_part)
            elif self.if_new_fct(current):
                other_part = self.parse_order2()
                subexpression = Mult(subexpression, other_part)
            else:
                break

        return subexpression

    def parse_order2(self):
        subexpression = self.parse_order3()
        if self.using() == '^':
            self.take_and_next("^")
            other_part = self.parse_order2()

            if isinstance(subexpression, EConst):
                return Exp(other_part)
            subexpression = Pow(subexpression, other_part)

        return subexpression


    def parse_order3(self):
        segm = self.using()
        if segm is None:
            raise ValueError("unexpected input")
        if segm == "-":
            self.take_and_next("-")
            return Mult(Num(-1), self.parse_order3())
        if segm.replace(".", "", 1).isdigit():
            self.take_and_next()
            if "." in segm:
                return Num(float(segm))
            return Num(int(segm))
        if segm.isalpha():
            self.take_and_next()
            if segm == "e":
                return EConst()
            return Var(segm)
        if segm == "(":
            self.take_and_next("(")
            subexpression = self.parse_order0()
            self.take_and_next(")")
            return subexpression
        if segm == r"\sin":
            self.take_and_next(r"\sin")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Sin(arg)
        if segm == r"\cos":
            self.take_and_next(r"\cos")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Cos(arg)
        if segm == r"\tan":
            self.take_and_next(r"\tan")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Tan(arg)
        if segm == r"\cot":
            self.take_and_next(r"\cot")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Cot(arg)
        if segm == r"\sinh":
            self.take_and_next(r"\sinh")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Sinh(arg)
        if segm == r"\cosh":
            self.take_and_next(r"\cosh")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Cosh(arg)
        if segm == r"\tanh":
            self.take_and_next(r"\tanh")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Tanh(arg)
        if segm == r"\coth":
            self.take_and_next(r"\coth")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Coth(arg)
        if segm == r"\ln":
            self.take_and_next(r"\ln")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Ln(arg)
        if segm == r"\exp":
            self.take_and_next(r"\exp")
            self.take_and_next("(")
            arg = self.parse_order0()
            self.take_and_next(")")
            return Exp(arg)
        if segm == r"\log":
            self.take_and_next(r"\log")
            self.take_and_next("_")
            if self.using() == "{":
                self.take_and_next("{")
                base = self.parse_order0()
                self.take_and_next("}")
            else:
                base = self.parse_order3()
            if self.using() == "(":
                self.take_and_next("(")
                arg = self.parse_order0()
                self.take_and_next(")")
            elif self.using() == "{":
                self.take_and_next("{")
                arg = self.parse_order0()
                self.take_and_next("}")
            else:
                raise ValueError("log arg need")
            return Log(base, arg)
        if segm == r"\frac":
            self.take_and_next(r"\frac")
            self.take_and_next("{")
            numerator = self.parse_order0()
            self.take_and_next("}")
            self.take_and_next("{")
            denominator = self.parse_order0()
            self.take_and_next("}")
            return Div(numerator, denominator)
        raise ValueError("unexpected symbol")


def parse(s):
    segments = segment(s)
    parser = Parser(segments)
    ans = parser.parse_order0()
    if parser.using() is not None:
        raise ValueError('unrecognised symbol ', parser.using())
    return ans

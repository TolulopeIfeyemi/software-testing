from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_add__mutmut: MutantDict = {}  # type: ignore # mutmut generated
@_mutmut_mutated(mutants_x_add__mutmut)
def add(a, b):
    return a + b
def x_add__mutmut_orig(a, b):
    return a + b
def x_add__mutmut_1(a, b):
    return a - b

mutants_x_add__mutmut['_mutmut_orig'] = x_add__mutmut_orig # type: ignore # mutmut generated
mutants_x_add__mutmut['x_add__mutmut_1'] = x_add__mutmut_1 # type: ignore # mutmut generated
mutants_x_subtract__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_subtract__mutmut)
def subtract(a, b):
    return a - b


def x_subtract__mutmut_orig(a, b):
    return a - b


def x_subtract__mutmut_1(a, b):
    return a + b

mutants_x_subtract__mutmut['_mutmut_orig'] = x_subtract__mutmut_orig # type: ignore # mutmut generated
mutants_x_subtract__mutmut['x_subtract__mutmut_1'] = x_subtract__mutmut_1 # type: ignore # mutmut generated
mutants_x_multiply__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_multiply__mutmut)
def multiply(a, b):
    return a * b


def x_multiply__mutmut_orig(a, b):
    return a * b


def x_multiply__mutmut_1(a, b):
    return a / b

mutants_x_multiply__mutmut['_mutmut_orig'] = x_multiply__mutmut_orig # type: ignore # mutmut generated
mutants_x_multiply__mutmut['x_multiply__mutmut_1'] = x_multiply__mutmut_1 # type: ignore # mutmut generated
mutants_x_divide__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_divide__mutmut)
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def x_divide__mutmut_orig(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def x_divide__mutmut_1(a, b):
    if b != 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def x_divide__mutmut_2(a, b):
    if b == 1:
        raise ValueError("Cannot divide by zero")
    return a / b


def x_divide__mutmut_3(a, b):
    if b == 0:
        raise ValueError(None)
    return a / b


def x_divide__mutmut_4(a, b):
    if b == 0:
        raise ValueError("XXCannot divide by zeroXX")
    return a / b


def x_divide__mutmut_5(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def x_divide__mutmut_6(a, b):
    if b == 0:
        raise ValueError("CANNOT DIVIDE BY ZERO")
    return a / b


def x_divide__mutmut_7(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a * b

mutants_x_divide__mutmut['_mutmut_orig'] = x_divide__mutmut_orig # type: ignore # mutmut generated
mutants_x_divide__mutmut['x_divide__mutmut_1'] = x_divide__mutmut_1 # type: ignore # mutmut generated
mutants_x_divide__mutmut['x_divide__mutmut_2'] = x_divide__mutmut_2 # type: ignore # mutmut generated
mutants_x_divide__mutmut['x_divide__mutmut_3'] = x_divide__mutmut_3 # type: ignore # mutmut generated
mutants_x_divide__mutmut['x_divide__mutmut_4'] = x_divide__mutmut_4 # type: ignore # mutmut generated
mutants_x_divide__mutmut['x_divide__mutmut_5'] = x_divide__mutmut_5 # type: ignore # mutmut generated
mutants_x_divide__mutmut['x_divide__mutmut_6'] = x_divide__mutmut_6 # type: ignore # mutmut generated
mutants_x_divide__mutmut['x_divide__mutmut_7'] = x_divide__mutmut_7 # type: ignore # mutmut generated

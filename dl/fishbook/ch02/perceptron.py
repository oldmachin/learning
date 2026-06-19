def AND(x1: float, x2: float):
    w1, w2, b = 0.5, 0.5, -1
    y = x1 * w1 + x2 * w2 + b
    return 1 if y >= 0 else 0;

def OR(x1: float, x2: float):
    w1, w2, b = 1, 1, -1
    y = x1 * w1 + x2 * w2 + b
    return 1 if y >= 0 else 0

def NAND(x1: float, x2: float):
    w1, w2, theta = -1, -1, 1.5
    y = x1 * w1 + x2 * w2 + theta
    return 1 if y >= 0 else 0

def XOR(x1: float, x2: float):
    return OR(AND(1 - x1, x2), AND(x1, 1 - x2))

from perceptron import AND, OR, NAND, XOR

def test_and():
    assert AND(0, 0) == 0
    assert AND(0, 1) == 0
    assert AND(1, 0) == 0
    assert AND(1, 1) == 1

def test_or():
    assert OR(0, 0) == 0
    assert OR(0, 1) == 1
    assert OR(1, 0) == 1
    assert OR(1, 1) == 1

def test_nand():
    assert NAND(0, 0) == 1
    assert NAND(0, 1) == 1
    assert NAND(1, 0) == 1
    assert NAND(1, 1) == 0

def test_xor():
    assert XOR(0, 0) == 0
    assert XOR(0, 1) == 1
    assert XOR(1, 0) == 1
    assert XOR(1, 1) == 0

if __name__ == "__main__":
    test_and(); print("AND ✅")
    test_or();  print("OR ✅")
    test_nand();print("NAND ✅")
    test_xor(); print("XOR ✅")
    print("全部通过！")
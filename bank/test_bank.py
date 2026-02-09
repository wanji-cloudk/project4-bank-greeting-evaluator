

from bank import value

def test_hello():
        assert value("hello") == 0

def test_h():
        assert value("h") == 20
def test_other():
    assert value("greetings") == 100
    assert value("salut") == 100

def test_case_insensitity():
    assert value("hello") == 0
    assert value("H") == 20
    assert value("Greetings") == 100

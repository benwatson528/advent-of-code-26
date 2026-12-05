from main.day05.rhythmic_factory import solve


def test_p1_simple():
    assert solve(parse_input("[9] [*9] [/2] [1->9] [oct] [bksp]")) == 4268


def test_p1_real():
    assert solve(parse_input("[/3] [*9] [1->9] [*6] [bksp] [oct] [3] [0->9] [6]")) == 20946


def test_p2_simple():
    assert solve(parse_input("[9] [*9] [/2] [1->9] [oct] [bksp]")) == 4268


def test_p2_real():
    assert solve(parse_input("[/3] [*9] [1->9] [*6] [bksp] [oct] [3] [0->9] [6]")) == 20946


def parse_input(s):
    return [x[1:len(x)-1] for x in s.split(" ")]

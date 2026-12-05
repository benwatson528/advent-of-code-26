from main.day05.rhythmic_factory import solve_p1, solve_p2


def test_p1_simple():
    assert solve_p1(parse_input("[9] [*9] [/2] [1->9] [oct] [bksp]")) == 4268


def test_p1_real():
    assert solve_p1(parse_input("[/3] [*9] [1->9] [*6] [bksp] [oct] [3] [0->9] [6]")) == 20946


def test_p2_simple():
    assert solve_p2(parse_input("[9] [*9] [/2] [1->9] [oct] [bksp]")) == 35332647


def test_p2_real():
    assert solve_p2(parse_input("[/3] [*9] [1->9] [*6] [bksp] [oct] [3] [0->9] [6]")) == 38466243


def parse_input(s):
    return [x[1:len(x)-1] for x in s.split(" ")]

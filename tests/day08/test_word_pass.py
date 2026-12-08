from main.day08.word_pass import solve_p1, solve_p2


def test_p1_simple():
    assert solve_p1("abcde", 60, 8) == "dceacbed"


def test_p1_real():
    assert solve_p1("swbchgpd", 1267, 16) == "sdpbwhcbpghcssbw"


def test_p2_simple():
    assert solve_p2("abcde", 60 + 100000000000000, 8) == "edebcaac"


def test_p2_real():
    assert solve_p2("swbchgpd", 1267 + 100000000000000, 16) == "dppcsdpghwbsdpgc"

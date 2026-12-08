from main.day08.word_pass import solve


def test_p1_simple():
    assert solve("abcde", 60, 8) == "dceacbed"


def test_p1_real():
    assert solve("swbchgpd", 1267, 16) == "sdpbwhcbpghcssbw"


def test_p2_simple():
    assert solve("abcde", 60 + 100000000000000, 8) == "edebcaac"


def test_p2_real():
    assert solve("swbchgpd", 1267 + 100000000000000, 16) == ""

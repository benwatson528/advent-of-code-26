import os
from pathlib import Path

from main.day02.fulminating_farmland import solve


def test_p1_simple():
    assert solve("roygbv") == 11
    assert solve("vbgyor") == 30
    assert solve("vvvvvv") == 35


def test_p1_real():
    assert solve(read_input("data/input.txt")) == 3585


def test_p2_simple():
    assert solve("vrvbvg", choose_longest_next=True) == 33
    assert solve("groovyyoyo", choose_longest_next=True) == 55
    assert solve("roygbvroygbvroygbv", choose_longest_next=True) == 103


def test_p2_real():
    assert solve(read_input("data/input.txt"), choose_longest_next=True) == 5977


def read_input(file_name):
    with open(os.path.join(Path(__file__).parent.absolute(), file_name)) as f:
        return f.read().splitlines()[0]

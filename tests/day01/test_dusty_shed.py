import os
from collections import Counter
from pathlib import Path

from main.day01.dusty_shed import solve


def test_p1_simple():
    assert solve(read_input("data/test_input.txt"), is_most_common=True) == 186276


def test_p1_real():
    assert solve(read_input("data/input.txt"), is_most_common=True) == 225441216


def test_p2_simple():
    assert solve(read_input("data/test_input.txt"), is_most_common=False) == 193050


def test_p2_real():
    assert solve(read_input("data/input.txt"), is_most_common=False) == 62025920


def read_input(file_name):
    with open(os.path.join(Path(__file__).parent.absolute(), file_name)) as f:
        return Counter([int(x) for x in f.read().splitlines()])

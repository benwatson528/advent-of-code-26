from pathlib import Path

from main.day04.perilous_pier import solve


def test_p1_simple():
    assert solve(read_input("data/test_input.txt")) == 16


def test_p1_real():
    assert solve(read_input("data/input.txt")) == 7979


def read_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        return f.read().splitlines()

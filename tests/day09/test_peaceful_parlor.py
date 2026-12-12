from pathlib import Path

from main.day09.peaceful_parlor import solve


def test_p1_small():
    assert solve(read_input("data/test_input_small.txt")) == 50104


def test_p1_large():
    assert solve(read_input("data/test_input_large.txt")) == 1853455


def test_p1_real():
    assert solve(read_input("data/input.txt")) == 0


def read_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        return {
            (i, j): char
            for j, line in enumerate(f)
            for i, char in enumerate(line)
            if char != "\n"
        }

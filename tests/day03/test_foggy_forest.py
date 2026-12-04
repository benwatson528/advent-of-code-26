from pathlib import Path

from main.day03.foggy_forest import solve, solve_rotated


def test_p1_simple():
    assert solve(read_input("data/test_input.txt")) == 5


def test_p1_real():
    assert solve(read_input("data/input.txt")) == 290


def test_p2_simple():
    assert solve_rotated(read_input("data/test_input_rotated.txt")) == 6


def test_p2_rotated_sparse():
    assert solve_rotated(read_input("data/test_input_rotated_sparse.txt")) == 6


def test_p2_scattered():
    assert solve_rotated(read_input("data/test_input_rotated_scattered.txt")) == 5


def test_p2_dense():
    assert solve_rotated(read_input("data/test_input_rotated_dense.txt")) == 196


def test_p2_real():
    assert solve_rotated(read_input("data/input.txt")) == 1115


def read_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        return {
            (i, j)
            for j, line in enumerate(f)
            for i, char in enumerate(line)
            if char == "#"
        }

from collections import defaultdict
from pathlib import Path

from main.day06.obscured_airfield import solve


def test_p1_simple():
    assert solve(read_input("data/test_input.txt")) == 6


def test_p1_real():
    assert solve(read_input("data/input.txt")) == 535


def read_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        lights = defaultdict()
        for l in f.read().splitlines():
            lights[int(l.split("-")[0])] = [int(s) for s in l.split("-")[1].split(",")]
        return lights

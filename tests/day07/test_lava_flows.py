import re
from pathlib import Path

from main.day07.lava_flows import solve


def test_p1_simple():
    assert solve(*read_input("data/test_input.txt"), "SHOVEL") == (10185, 13797)


def test_p1_real():
    assert solve(*read_input("data/input.txt"), "SHOVEL") == (17123, 16607)


def test_p2_real():
    assert solve(*read_input("data/input.txt"), "X") == (17123, 16607)


def read_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        known_coords = {}
        between = {}
        relative = {}
        for l in f.read().splitlines():
            if "is at" in l:
                name, x, y = re.match(r"(.*) is at (.*),(.*)", l).groups()
                known_coords[name] = int(x), int(y)
            elif "is between" in l:
                name, p1, p2 = re.match(r"(.*) is between (.*) and (.*)", l).groups()
                between[name] = p1, p2
            else:
                name, x, y, other = re.match(r"(.*) is (.*),(.*) from (.*)", l).groups()
                relative[name] = int(x), int(y), other
        return known_coords, between, relative

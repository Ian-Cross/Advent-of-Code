from collections import Counter
from math import prod

from reused import arguments, read_file

PATH = "2026/day01/test.txt"

def counts(path):
  c = Counter(read_file(path or PATH, return_type=int, strip=True))
  return sorted(c, key=c.get)


def part1(path):
  return prod(counts(path)[3:])


def part2(path):
  return prod(counts(path)[:3])


if __name__ == "__main__":
  arguments(part1, part2)
  print("\n")
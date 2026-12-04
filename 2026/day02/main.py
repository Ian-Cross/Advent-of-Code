from reused import arguments, read_file
from collections import Counter

PATH = "2026/day02/test.txt"

waypoints = "roygbv"
greedy_order = "rvbgyo"

def walk(position, target):
  distance = (waypoints.index(target) - position) % len(waypoints) or len(waypoints)
  return position + distance


def total_distance(pattern):
  position = 0
  for step in pattern:
    position = walk(position, step)
  return position


def load(path):
  return read_file(path or PATH, return_type=str, strip=True)[0]


def part1(path):
  return total_distance(load(path))


def part2(path):
  counts = Counter(load(path))
  pattern = "".join(c * counts[c] for c in greedy_order)
  return total_distance(pattern)


if __name__ == "__main__":
  arguments(part1, part2)
  print("\n")

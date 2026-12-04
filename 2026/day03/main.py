from reused import arguments
from common.grid import Grid

PATH = "2026/day03/test.txt"

def count_squares(trees, rotated):
  squares = 0
  for r, c in trees:
    for r2, c2 in trees:
      dr, dc = r2 - r, c2 - c
      if dc <= 0 or dr < 0 or (dr and not rotated):
        continue
      if (r2 + dc, c2 - dr) in trees and (r + dc, c - dr) in trees:
        squares += 1
  return squares

def part1(path):
  forest = Grid.from_path(path or PATH)
  return count_squares(set(forest.find_all("#")), rotated=False)

def part2(path):
  forest = Grid.from_path(path or PATH)
  return count_squares(set(forest.find_all("#")), rotated=True)


if __name__ == "__main__":
  arguments(part1, part2)
  print("\n")

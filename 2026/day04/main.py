from reused import arguments, read_file

PATH = "2026/day04/test.txt"

missing = '?'

def foldable(pieces):
  instruction = list(pieces[0])
  for piece in pieces[1:]:
    for i in range(len(instruction)):
      if instruction[i] == missing:
        instruction[i] = piece[i]
      if piece[i] == missing:
        continue
      if instruction[i] != piece[i]:
        return False
  return True

def min_instructions(barcode):
  for i in range(1, len(barcode) + 1):
    pieces = []
    for x in range(0, len(barcode), i):
      piece = list(barcode[x:x+i])
      if len(piece) < i:
        piece += missing * (i - len(piece))
      pieces.append(piece)

    if foldable(pieces):
      return i

def part1(path):
  file_data = read_file(path or PATH, return_type=str, strip=True)
  return sum(min_instructions(line) for line in file_data)


def part2(path):
  file_data = ''.join(read_file(path or PATH, return_type=str, strip=True))
  return min_instructions(file_data)


if __name__ == "__main__":
  arguments(part1, part2)
  print("\n")
from .square import Square
from common.constants import CARDINAL_NEIGHBOURS, NEIGHBOURS
from common.tuples import add_tup

class Grid:
  def __init__(self, data = None, callback = None):
    """Grid() for an empty grid, Grid(lines) to fill it straight away."""
    self.matrix = None
    self.height = None
    self.width = None
    if data is not None:
      self.fill(data, callback=callback)

  @classmethod
  def from_path(cls, path, callback = None) -> "Grid":
    """Grid from a file, one row per line: Grid.from_path(path or PATH)."""
    with open(path) as file:
      return cls([line.strip() for line in file if line.strip()], callback=callback)

  def __str__(self):
    """Rows of cell values: print(grid)."""
    return "\n".join("".join(str(square.data) for square in row) for row in self.matrix)

  def __getitem__(self, pos: tuple[int,int]):
    """grid[(row, col)] -> value."""
    return self.get(pos)

  def __setitem__(self, pos: tuple[int,int], value) -> None:
    """grid[(row, col)] = value."""
    self.set(pos, value)

  def __contains__(self, pos: tuple[int,int]) -> bool:
    """(row, col) in grid -> in bounds."""
    return self.in_bounds(pos)

  def __iter__(self):
    """for pos, value in grid: row by row."""
    for y, row in enumerate(self.matrix):
      for x, square in enumerate(row):
        yield (y, x), square.data

  def display(self,delim='', line_break = True) -> None:
    if delim == '' and line_break:
      print(self)
      return
    for y, row in enumerate(self.matrix):
      for x, col in enumerate(row):
        col.display(delim)
      if (line_break): 
        print()

  def fill(self, grid, callback = None) -> None:
    matrix = []
    max_width = 0
    for y,line in enumerate(grid):
      row = []
      for x,el in enumerate(line):
        row.append(Square(el))
        if callback:
          callback(row,y,row[-1],x)

      if len(row) > max_width:
        max_width = len(row)

      matrix.append(row)
    self.height = len(matrix)
    self.width = max_width
    self.matrix = matrix

  def traverse(self,callback = lambda row,row_num,col,col_num: None) -> None:
    for y, row in enumerate(self.matrix):
      for x, col in enumerate(row):
        callback(row,y,col,x)

  def insert_row(self,row,idx):
    
    if len(row) != self.width:
      return -1
    
    self.height += 1
    self.matrix.insert(idx,row)
  
  def insert_column(self,col,idx):

    if len(col) != self.height:
      return -1

    self.width += 1
    for row_num, row in enumerate(self.matrix):
      row.insert(idx,col[row_num])

  def in_bounds(self,pos: tuple[int,int],n: tuple[int,int] = None) -> bool:
    new_pos = pos if n is None else add_tup(pos, n)

    if new_pos[1] >= self.width or new_pos[1] < 0:
      return False
    if new_pos[0] >= self.height or new_pos[0] < 0:
      return False
    return True
  
  def at(self,pos: tuple[int,int]) -> Square:
    return self.matrix[pos[0]][pos[1]]

  def get(self,pos: tuple[int,int]):
    return self.matrix[pos[0]][pos[1]].data

  def set(self,pos: tuple[int,int],value) -> None:
    self.matrix[pos[0]][pos[1]].data = value

  def rotate_90(self,clockwise = True):
    if clockwise:
      self.matrix = [list(row) for row in zip(*self.matrix[::-1])]
    else:
      self.matrix = [list(row) for row in zip(*self.matrix)][::-1]
    self.height, self.width = self.width, self.height

  def neighbours(self, pos: tuple[int,int], diagonal = False) -> list[tuple[int,int]]:
    """In-bounds positions around pos; diagonal=True includes corners."""
    offsets = NEIGHBOURS if diagonal else CARDINAL_NEIGHBOURS
    return [n for n in (add_tup(pos, o) for o in offsets) if self.in_bounds(n)]

  def find_all(self, value) -> list[tuple[int,int]]:
    """Positions whose data == value, row by row."""
    return [(y, x) for y, row in enumerate(self.matrix) for x, square in enumerate(row) if square.data == value]

  def find(self, value) -> tuple[int,int] | None:
    """First position whose data == value, or None."""
    return next(iter(self.find_all(value)), None)

  def size(self):
    return (self.height,self.width)
  
  def count(self):
    return self.height * self.width
  
  def row(self,idx: int) -> list[Square]:
    return self.matrix[idx]

  def column(self,idx: int) -> list[Square]:
    return [row[idx] for row in self.matrix]

  def copy(self) -> "Grid":
    """Independent copy; cell values are shared, so copy mutable values yourself."""
    new = type(self)()
    new.matrix = [[Square(square.data) for square in row] for row in self.matrix]
    new.height, new.width = self.height, self.width
    return new
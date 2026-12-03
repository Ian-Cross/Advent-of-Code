class UnionFind:
  """Disjoint sets of hashable items; items are added on first use.

  uf = UnionFind(); uf.union('a', 'b'); uf.connected('a', 'b') -> True
  """

  def __init__(self, items=()):
    self.parent = {}
    self.sizes = {}
    for item in items:
      self.add(item)

  def add(self, item):
    if item not in self.parent:
      self.parent[item] = item
      self.sizes[item] = 1

  def find(self, item):
    """Representative of item's set."""
    self.add(item)
    root = item
    while self.parent[root] != root:
      root = self.parent[root]
    while self.parent[item] != root:  # path compression
      self.parent[item], item = root, self.parent[item]
    return root

  def union(self, a, b):
    """Merge the sets holding a and b; False if already together."""
    root_a, root_b = self.find(a), self.find(b)
    if root_a == root_b:
      return False
    if self.sizes[root_a] < self.sizes[root_b]:
      root_a, root_b = root_b, root_a
    self.parent[root_b] = root_a
    self.sizes[root_a] += self.sizes.pop(root_b)
    return True

  def connected(self, a, b):
    return self.find(a) == self.find(b)

  def size(self, item):
    """Size of the set holding item."""
    return self.sizes[self.find(item)]

  def groups(self):
    """Every set as a list of members."""
    groups = {}
    for item in self.parent:
      groups.setdefault(self.find(item), []).append(item)
    return list(groups.values())

  def __len__(self):
    """Number of separate sets."""
    return len(self.sizes)

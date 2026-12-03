import re


def ints(text, negative=True):
  """All integers in text: ints("x=-3, y=12") -> [-3, 12].
  negative=False for ranges like "11-22" -> [11, 22]."""
  return [int(n) for n in re.findall(r"-?\d+" if negative else r"\d+", text)]



class Square:
  def __init__(self,data):
    self.data = data

  def display(self,delim='\n'):
    print(self.data,end=delim)

  def __eq__(self,other):
    if not isinstance(other,Square):
      return NotImplemented
    
    return self.data == other.data

  # Hashes by data: don't change data while the Square is in a set or dict key.
  def __hash__(self):
    return hash(self.data)
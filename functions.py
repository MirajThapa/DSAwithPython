class MeraList:

  def __init__(self):
    self.size = 1
    self.n = 0
    self.A = self.__make_array(self.size)

  def __len__(self):
    return self.n

  def __str__(self):
    result = ""
    for i in range(self.n):
      result =  result[:-1] + str(self.A[i]) + ','
    
    return '[' + result[:-1] + ']'

  def __getitem__(self,index):
    if 0 <= index < self.n:
      return self.A[index]

    else:
      return 'IndexError: Index out of range'


  def append(self,item):
    if self.n == self.size:
        #resize
        self.__resize(self.size * 2)
    
    self.A[self.n] = item
    self.n = self.n + 1

  def pop(self):
    if self.n == 0:
      return "Error"

    print(self.A[self.n-1])
    self.n = self.n-1

  def clear(self):
    self.size = 1
    self.n = 0

  def find(self,item):
    for i in range(self.n):
      if self.A[i] == item:
        return i
    
    return 'ValueError: Not in list'



  def __resize(self, new_capacity):
    B = self.__make_array(new_capacity)
    self.size = new_capacity
    for i in range(self.n):
      B[i] = self.A[i]
    
    # 
    self.A = B


  def __make_array(self,capacity):
    return (capacity * ctypes.py_object)()
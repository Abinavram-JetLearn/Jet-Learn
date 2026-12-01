class Stack():
    def __init__(self, size):
        self.elements = []
        self.size = size
        self.top = None
    def Push(self, value):
        if len(self.elements) < self.size:
            self.elements.append(value)
        else:
            print("maximum values reached")
    def Pop(self):
        if len(self.elements) > 0:
            self.elements.pop(-1)
        else:
            print("no values to pop")
    def Peek(self):
        if len(self.elements) > 0:
            print(self.elements[-1])
        else:
            print("no values to peek")
    def Printstack(self):
        print(self.elements)

s1 = Stack(3)
s1.Push("hi")
s1.Push("bye")
s1.Pop()
s1.Peek()
s1.Printstack()
class Queue():
    def __init__(self, size):
        self.elements = []
        self.size = size
        self.front = None
        self.rear = None
    def Enqueue(self, value):
        if len(self.elements) < self.size:
            self.elements.append(value)
        else:
            print("maximum values reached")
    def Dequeue(self):
        if len(self.elements) > 0:
            return self.elements.pop(0)
        else:
            print("no values to dequeue")
    def Rear(self):
        if len(self.elements) > 0:
            return self.elements[-1]
        else:
            print("no values to peek Rear")
    def Front(self):
        if len(self.elements) > 0:
            return self.elements[0]
        else:
            print("no values to peek Front")
    def PrintQueues(self):
        print(self.elements)

# s1 = Queue(10)
# s1.Enqueue(1)
# s1.Enqueue(2)
# s1.Enqueue(3)
# s1.Enqueue(4)
# s1.Enqueue(5)
# s1.Rear()
# s1.Front()
# s1.Dequeue()
# s1.PrintQueues()
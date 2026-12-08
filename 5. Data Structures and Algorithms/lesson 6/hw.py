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

tickets = Queue(10)
tickets.Enqueue("Alice")
tickets.Enqueue("Bob")
tickets.Enqueue("Charlie")
tickets.Enqueue("David")
while len(tickets.elements) > 0:
    person = tickets.Dequeue()
    print(person, "bought a ticket.")
tickets.PrintQueues()
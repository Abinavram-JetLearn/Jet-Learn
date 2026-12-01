from queue import Queue
import random

answer = int(input("Number of players? "))
s1 = Queue(answer)
for i in range(answer):
    s1.Enqueue(input("Enter Player Name: "))
n = random.randint(1,answer)
for i in range(answer - 1):
    for j in range(n):
        s1.Enqueue(s1.Dequeue())
    print(f"{s1.Dequeue()} is out")

print(f"The winner is {s1.Rear()}")
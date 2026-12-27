class PriorityQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value, priority):
        self.queue.append((priority, value))
        self.queue.sort()

    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print("Deleted:", self.queue.pop(0)[1])

    def peek(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print("Front element:", self.queue[0][1])

    def display(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print("Priority Queue:", self.queue)

    def count(self):
        print("Total elements:", len(self.queue))


q = PriorityQueue()

q.enqueue("Amit", 3)
q.enqueue("Priya", 1)
q.enqueue("Rahul", 2)

q.display()
q.peek()
q.dequeue()
q.display()
q.count()
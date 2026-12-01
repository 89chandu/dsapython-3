class Queue:

    def __init__(self):
        self.queue = []

    #insert element
    def enqueue(self,value):
        self.queue.append(value)
        print(value, "Added")

    #Remove Element
    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is Empty ")
        else:
            print(self.queue.pop(0), "Removed") 

    #Show Front Element
    def front(self):
        if len(self.queue) == 0:
            print("Queue is empty ")
        else:
            print("Front :",self.queue[0])

    #Display Queue
    def display(self):
        print("Queue",self.queue) 


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()
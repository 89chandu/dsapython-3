# collection.deque

# deque : Double ended queue

# isme me hum : dono taraf se : element insert and remove kr skte 

from collections import deque

queue = deque()

# enequeue
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue :",queue)

# Dequeue
queue.popleft()
print("After Dequeue :",queue)

# Front
print("Front",queue[0])
# Rear
print("Rear",queue[-1])



# append() - rear me insert
# appendleft() - front me insert

# pop() - rear se remove
# popleft() - front se remove
# Queue : FIFO 
# First in First out

# Queue me hone wale opeartions

# Enqueue  : element ko insert krna
# dequeue  : Element ko remove karna
# Front    : First element ko dekhna
# Rear     : last element dekhna
# isEmpty  : queue khali hain ya nhi 


queue = []

# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue :",queue)

# Dequeue 
queue.pop(0)

print("After Dequeue :",queue)

# Front 
print("Front :",queue[0])

# Rear
print("Rear :",queue[-1])
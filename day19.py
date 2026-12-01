# Time Complexity

# Push - O(1) 
# Pop  - O(1)
# peek - O(1)
# isEmpty - O(1)
# search - O(N)


# Stack kaha use hota hai ?????

# 1. Undo/Redo - Text editor me last action ko undo krna 
# 2. Browser history me navigation krna
# 3. Function call stack and Recursionn manage krna
# 4. parenthesis manage : Bracket balanced , hai yaa nhi check krna


# Stack Implement Using Class

class Stack:
    def __init__(self):
        self.stack = []

    # Insert Element
    def push(self,value):
        self.stack.append(value)
        print(value,"Added")

    # Remove element Element
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print(self.stack.pop() , "Removed")  

    # Show Top Element 
    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty")  
        else:
            print("Top :",self.stack[-1])  

    # Display Stack
    def display(self):
        print("Stack :",self.stack)

    # def size():
    #         # 

    # def clear():
    #         #         


s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()

s.peek()

# s.pop()

# s.display()
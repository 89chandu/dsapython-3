# what is balanced paranthesis ???

# () - balanced
# {[()]}  - balanced
# ([)] - not balanced
# ( ) ) - not balanced


# Logic Samjho :

# hum stack ka use krege

# 1. Opening bracket mile to stack me push kro
# 2. closing bracket mile to stack ka top check kro
# 3. matching bracket mile to pop kro
# 4. end me stack empty hai , to Balanced 
# nhi to not balanced

# def check_brackets(s):

#     stack = []

#     for ch in s:

#         # opening brackets

#         if ch == '(' or ch == '{' or ch == '[':
#             stack.append(ch)

#         #closing brackets 

#         else:
#             if len(stack) == 0:
#                 return False

#             top = stack.pop() 

#             if ch == ')' and top != '(':
#                 return False
#             if ch == '}' and top != '{':
#                 return False
#             if ch == ']' and top != '[':
#                 return False

#     return len(stack) == 0


# s = "{[()]}"

# if check_brackets(s):
#     print("balanced")
# else:
#     print("Not Balanced")    




# Reverse a String Using Stack

# hello
# olleh

# Stack : LIFO(last in first out)  
# string ke sare character ko stack me dal do (push)
# uske baad pop kr do , string reverse ho jayegi 

def reverse_string(s):

    stack = []

    # push character 

    for ch in s:
        stack.append(ch)

    result = ""

    # pop character   
   
    while len(stack) > 0:
        result = result + stack.pop() 

    return result 

text = "HELLO"
print("Original ",text)
print("Reversed :",reverse_string(text))   

# Practice Question : Next Greater Element Using Stack


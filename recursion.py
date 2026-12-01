# Recursion :
# what is recursion ? 
# jab function khud ko hee call karta hain use 
# recursion kahte hai 

# when function it self , called recusion

# def add():
#     a = 5
#     b = 6
#     print(a+b)

#     add(3,6)


def factorial(n):

    if n == 0 or n==1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))






# Base case ?

# Base case ek condition , jaha pr recusrion 
# stop ho jata hai

def print_num(n):
    if n == 0:
        return
    print(n)

    print_num(n-1)

print_num(5)  



# Recursive Case 
# woh part jaha par function khud ko call karta hai 
# recursive case kaha jata hai



def factorial(n):

    if n == 0 or n==1: #base case 
        return 1

    return n * factorial(n - 1) #recursive case

print(factorial(5))



# Recursion - Function Call Stack

# what ??
# Function call stack ek memory mechanism hai 
# jo function calls ko manage karta hai 

# LIFO (last in , first out) , principal follow karta hai 
# (matalb jo function sabse last me call hua hai , woh sabse pahel compelte hoga)

def fun(n):
    if n == 0:
        return
    print(n)
    fun(n - 1)
    print("Returning :",n)

fun(3)    






# Example : Print 1 To N

def print_num(n):

    if n == 0:
        return

    print_num(n - 1)

    print(n)

print_num(25)    




    


# Dry Run


n = 5

5 == 0

# print_num(5)
#     print_num(4)
#         print_num(3)
#             print_num(2)
#                 print_num(1)
#                     print_num(0)
#                             return




# count digit using recursion

def count_digit(n):

    if n == 0:
        return 0

    return 1 + count_digit(n // 10)

num = 1234
print("--------Count Digits--------")
print("Total Digits :",count_digit(num))









num = 1234
count = 0

while num > 0:
    # digit = num % 10
    count = count + 1
    num = num // 10

print(count)    








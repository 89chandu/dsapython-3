# # # # problem :
# # # #  add  two numbers 

# # # a = 2
# # # b = 2

# # # c = a + b

# # # print(c)

# # # # start
# # # # input 2 varriables
# # # # opeartion perform : a + b
# # # # output c
# # # # end







# # # # step 1 

# # # # left = 0
# # # # right = 6
# # # # answer = 3

# # # # 0 <= 8

# # # # mid = 0 + 6 // 2 = 3

# # # # 4 == 4

# # # # step 2 :

# # # # left = 4
# # # # right = 6
# # # # answer = 4

# # # # mid = 4 + 6 // 2 = 5

# # # # left = 4
# # # # right = 4

# # # # mid = 4



# # # arr = [40,50,60,70,10,20,30]

# # # step 1 :

# # # left = 0
# # # right = 6

# # # target = 20

# # # mid = 0 + 6 // 2 = 3

# # # 70 == 20 false 

# # # 40  <= 70

# # 40 <= 20 < 70

# # # left = 4


# # # step 2 

# # # left = 4
# # # right = 6

# # # target = 20

# # #mid  4 + 6 // 2 = 5

# #  20 == 20






















# # 

# # 0 + 6 // 2 = 3


# # [40,50,60,70,10,20,30]

# # arr[mid] <= arr[right]





# # step 1:

# # left =  0
# # right = 6

# # minimum = 10

# # mid  = 0 + 6 // 2 = 3

# # 70  > 30
# # left = 4


# # step 2 :

# # left = 4
# # right = 6

# # minimum = 10


# # mid = 4 + 6 // 2 = 5

# # 20 > 30

# # right = 5

# # step :3


# # left  = 4
# # right = 5

# # minimum = 10

# # mid  = 4 + 5 // 2 = 4

# # 10 > 20

# # right = 4



# # problem hau find an element in given array , if not present 
# # return -1 , use binary search

# # 

# arr = [2,4,6,8,10,12,14]
# target = 8

# left = 0 
# right = len(arr) - 1 
# answer = -1

# while left <= right:
#     mid = (left + right) // 2

#     if arr[mid] == target:
#         answer = mid
#         break
        
#     elif arr[mid] < target:
#         left = mid + 1

#     else:
#         right = mid - 1  


# if answer == -1:
#     print("Element not found in an array")
# else:
#     print("Element found at index :" ,answer)         

         





def binary_search(arr,target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left+right) // 2
        if arr[mid] == target:
            return mid  
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return - 1    



print("element found at :",binary_search([1,2,3,4,5],7))





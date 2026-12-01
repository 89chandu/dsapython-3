# # # Arrays and Python List

# # # Array Kya Hota hai ?

# # # Array ek Data structure , 

# # # a = 7
# # # nums = [1,23,4]

# # # indexing : 0

# # # Python List 

# # nums = [1,2,3,4,5]
# # nums[1]

# # # append(3)
# # # insert(0,9)
# # # remove()
# # # pop()

# # # indexing = 0




# # Data Structure :

# # 1 .  Primitive - Integer , float , boolean
# # 2 .  Non Premitive - list , tree, graph etc

# # integer (int) - 25,-10
# # float - 3.5
# # boolean(bool) - True/False
# # Character  - "A" , str 
# # Complex - 2+3i



# # Non - premitive 

# # 1 . Linear Data structure
# # Elements ek sequence me arraged hote hai , 
# # traversal me ek element se dusre par jate hai


# # Array
# # Linked List
# # Stack
# # Queue
# # Deque

# # 2 . Non Linear Data structure
# # Elements hierarchical yaa network -like , organized hote hai

# # Trees
# # Heaps
# # Graphs
# # Tries
# # Disjoint Set / Union-Find




# # Arrays

# # Find maximum and minimum
# # max() min()

# # numbers = [45,12,89,34,7,65]

# # maximum = numbers[0]
# # minimum = numbers[0]


# # for num in numbers:
# #     if num > maximum:
# #         # update the value of maximum
# #         maximum = num

# #     if num < minimum:
# #         minimum = num

# # print("Maximum :",maximum)
# # print("Minimum :",minimum)   

# # O(n)
# # O(1)






# # Reverse an array

# # numbers = [10,20,30,40,50,60,70,80]

# # left = 0
# # right = len(numbers) - 1
# # while left < right:
# #     numbers[left] , numbers[right] = numbers[right] , numbers[left]

# #     left = left + 1
# #     right = right - 1
# #     # print(numbers)
# # print(numbers)    


# # Remove Duplicates


# # numbers = [10,20,30,10,40,50,40,30]

# # unique = []
# # duplicate = []

# # for num in numbers:
# #     if num not in unique:
# #         unique.append(num)
# #     else:
# #         duplicate.append(num)    

# # print(unique)
# # print(duplicate)  
# # 



# # improve TC  O(n) - O(logn)
# # Binary Search

# # Binary search me hum poori list ke ek - ek element ko check nhi karte hai ,
# # Hum har step me search area ko aadha(half) kar dete hai .


# # Note: Binary Search Sirf Sorted array par lagti hai 


# numbers = [10,20,30,40,50,60,70,80,90]
# target = 50

# left = 0
# right = len(numbers) - 1

# while left <= right:

#     mid = (left+right) // 2

#     if numbers[mid] == target:
#         print("Element found at index :",mid)
#         break
#     elif numbers[mid] < target:
#         left = mid + 1
#     else:
#         right = mid - 1   
# else:
#     print("Element not found") 


    


#  # Time Complexity : O(logn) 














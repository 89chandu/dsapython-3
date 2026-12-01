# # bubble sort
# # Bubble sort mein hum adjacent(aas paas) wale elements ko compare 
# # krte hai : agar left element , right element se bada hai , 
# # toh dono ko swap kr dete hai

# arr = [5,3,8,2,1]

# n = len(arr)


# for i in range(n):
#     for j in range(0, n - i - 1):

#         if arr[0] > arr[0+1]:
#             arr[j] , arr[j+1] = arr[j+1], arr[j]

# print(arr)        

# # pass 1 :

# # [5,3,8,2,1]

# # [3,5,8,2,1]

# # [3,5,2,8,1]

# # [3,5,2,1,8]









# # step 1 :
# #  0 - 5
# # i = 0 ,
# # n = 5

# # 0 , n - 0 - 1 
# # 5 - 0 - 1 = 4

# # j = 0 , j = 1 , j = 2 , j = 3 , j = 4 stop

# 5 > 3

# # 3 , 5 , 8 , 2 ,1

# # j = 1

# # 5 > 8

# # 3 , 5 , 8 , 2 ,1

# # j = 2

# # 8 > 2

# # 3 , 5 , 2 , 8 , 1

# # j = 3

# # 8 > 1

# # 3 , 5, 2 , 1, 8

# # i = 1

# # j = 0 , j = 1 , j = 2, j = 3

# 3 > 5


# Selection Sort 

# Selection sort me hum array ke minimum element ko find krte hai
# aur use starting position pr place kr dete hai


# arr = [64 , 25 , 12 , 22 , 11]

# n = len(arr)

# for i in range(n):

#     min_index = i

#     for j in range(i+1 , n):

#         if arr[j] < arr[min_index]:
#             min_index = j

#     arr[i] , arr[min_index] = arr[min_index] , arr[i]

# print(arr)           




# 11 , 64 , 25 , 12 , 22

# 11, 12 , 64 , 25 , 22

# 11, 12 , 22 , 64, 25

# 11, 12 , 22 , 25 , 64

















# Insertion Sort

# Insertion sort ko hum 2 parts me imagine krte hai 

# Sorted part : jisme element already sorted hai
# Unsorted part : jisme elements ko abhi arrange krna hai 

# arr = [5,3,4]
# n = len(arr)

# for i in range(1,n):
#     key = arr[i]
#     j = i - 1
#     while j >= 0 and arr[j] > key:
#         arr[j+1] = arr[j]
#         j = j - 1

#     arr[j + 1] = key

# print(arr)        


# [5,3,4,1,2]

# n = 5

# 1 - 5
# step 1 : 
# i = 1
# key  = arr[i] = arr[1] = 3
# j = i - 1 , 1 - 1 = 0

# 0 >= 0 and 5 > 3


# arr[1] = arr[0]
# 3 = 5

# j = 0 - 1 = 1
# arr[j + 1] = 3 

# 3 , 5 , 4 , 1 , 2

# Step 2 : 

# i = 2
# key = 4
# j = 2 - 1 = 1

# 1 >= 0 and 5 > 4

# 4 = 5

# j = 1 - 1 = 0

# arr[j + 1] = 4

# 3 , 4 , 5 , 1 ,2

# step 3

# i = 3
# key = 1
# j = 3 - 1 = 2

# 2 >= 0 and 5 > 1
# 1 = 5
# j = 1
# arr[j + 1] = 1

# 5 = 1

# 3 , 4 , 5 , 1 , 2















# step 1 :
# [5,3,4]
# i = 1 
# key = arr[1] = 3
# j = i - 1 = 0

# while check 
# 0 >= 0 and 5 > 3

# arr[0 + 1] = arr[0]
# 3 = 5

# [5 , 5 , 4]

# # j = j - 1 = 0 - 1 = -1

# arr[-1+1] = 3
# arr[0] = 3

# [3,5,4]



# step 2

# i = 2


# key = arr[2] = 4
# j = 2 - 1 =  1

#   1 >= 0 and 5 > 4

arr[1+1] = 4
arr[1] = 5

4 = 5

# [3,5,5]

j = 1 - 1 = 0

arr[0+1] = 4

# [3,4,5]

# i = 3

# stop














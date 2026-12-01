# step 1

# left = 0
# right = 8
# target = 70

# mid = 0 + 8 // 2 = 4

# 50 == 70 false

#  50 < 70
# left = mid + 1
# left = 4 + 1
# left = 5

# # step 2 
# left = 5
# right = 8
# target = 70

# mid = 5 + 8 // 2
# mid = 6




# step 1
# left = 0
# right = 8

# target = 30

# mid = 0 + 8 // 2
# 4

# 50 == 30 if false

# 50 < 30 elif false

#  right = 4 - 1 = 3


# step 2

# left = 0
# right = 3
# target = 30

# mid = 0 + 3 // 2 = 1

# 20 < 30
# left = 2


# step 3

# left = 2
# right = 3

# mid = 2 + 3 // 2 = 2

# 30 == 30













# 

# left = 0

# right = 8

# target = 50

# mid = 0 + 8 = 2 = 4

# numbers[4] = 50 == 50
# 




# Problems based on Binary search

# 1.First Occurence
# 2.Last Occurence
# 3.count Occurence

# 1.

# arr = [2,4,4,4,4,6,8]
# target = 4

# output = 1

# 2 .
# arr = [2,4,4,4,4,6,8]
# target = 4
# output = 4


# 3 .

# arr = [2,4,4,4,4,6,8]
# target = 4
# output = 4




def binary_search(numbers,target):
    left = 0
    right = len(numbers) - 1

    while left <= right:

        mid = (left+right) // 2

        # binary_search()

        if numbers[mid] == target:
            print("Element found at index :",mid)
            break
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1   
    else:
        print("Element not found") 


# binary_search([10,20,30,40,50],50)

# binary_search([10,20,30,40,50],20) 

# binary_search([1,2,3,4,5,7,8],4)






# first occurence


def first_occurence(arr,target):
    left = 0
    right = len(arr) - 1
    answer = -1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            answer = mid
            right = mid - 1

        elif arr[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return answer   


print("First Occurence :",first_occurence([2,4,2,4,4,6,8],9))






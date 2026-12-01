# Merge Sort :

# Merge Sort ek sorting algorithm hai jo array ko repeadly 
# two halves mein devide krta hai
# phir un smaller arrays ko sorted order me merge krta hai

# iske 3 steps hai 

# 1 : Divide : array ko two halves mein devide kro
# 2: Conquer : har half ko recursiverly sort kro
# 3 : Merge : Sorted halves ko combine kro

# arr = [8,4,2,6]

# step 1:

# 8 4 2 6

# 8 4 , 2 6

# 4 8 , 2 6


# 2 4 6 8


def merge_sort(arr):

    if len(arr) <= 1:
        return arr

# step 1 : find middle position
    mid = len(arr) // 2

# step 2: create two empty list
    left = []
    right = []

# step 3 : copy first half into left 

    for i in range(mid):
        left += [arr[i]]

# step 4 : copy second half into right         

    for i in range(mid , len(arr)):  
        right  += [arr[i]]  

# step 5:sort both list
    left = merge_sort(left)
    right = merge_sort(right) 



# step 6 : Merge Both Sorted List

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result += [left[i]]
            i = i + 1
        else:
            result += [right[j]]
            j = j + 1

    while i < len(left):
        result += [left[i]]
        i = i + 1

    while j < len(right):
        result += [right[j]]
        j = j + 1  
    return result


print(merge_sort([7,3,6,9,1,5,8]))


# 5 2 4 1 (Dry Run Practice)

# 1 2 4 5

# 5 2 , 4 1 

# 2 5 , 1 4

      



        












 




    






# result =  [2,4,6,8]

i = 1
j = 1

# 8 4 2 6

# left = [4,8]
# right = [2,6]

#  0 < 2 and 0 < 2

8 < 2

# else

# result += [right[j]]


0 < 2

1 < 2








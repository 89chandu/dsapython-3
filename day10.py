# Quick Sort :

# Quick sort me huj ek Element Ko Pivot element select krte hai 
# 
# 1.Pivot se smaller element ko left side 
# 2.Pivot se greater element right side me 
# 3.phir left aur right dono parts ko recursively sort krte hai 


# arr = [5,3,8,2,7]

# Pivot : 7

# left = [5,3,2]
# right = [8]



def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    pivot = arr[mid]

    left = []
    right = []

    for i in range(1,len(arr)):

        if i == mid:
            continue
        
        if arr[i] < pivot:
            left += [arr[i]]
        else:
            right += [arr[i]]  

    return quick_sort(left) + [pivot] + quick_sort(right)

print(quick_sort([5,3,8,2,7]))





# [5,3,8,2,7]

# pivot = 5

# left = [3,2]
# right = [8,7]






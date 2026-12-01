# Reverse an array using recursion

def reverse_array(arr, left , right):

    # base case
    if left >= right:
        return

    # swap elements
    temp = arr[left]
    arr[left] = arr[right]
    arr[right] = temp

    # recursive call
    reverse_array(arr,left+1,right-1)

arr = [1,2,3,4]
reverse_array(arr,0,len(arr) - 1)
print("Reversed Array :",arr) 




# Linear Search Using Recursion

def linear_search(arr,target,index):

    # base case
    if index == len(arr):
        return -1

    # check current element
    if arr[index] == target:
        return index

    # recursive call
    return linear_search(arr,target,index+1)


arr = [1,2,3,4,3]
target = 6

result = linear_search(arr,target,0)

if result != -1:
    print("Element mil gya index number par :",result)
else:
    print("Element not found")   


#   Recursive linear search se first occurence and last occurence
#  wale question kkrna hai


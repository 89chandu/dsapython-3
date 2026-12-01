# # Container with most water - Two Pointer


# arr = [1,8,6,2,7,4,8,3,5]
# left = 0
# right = len(arr) - 1

# max_water = 0
# while left < right:

#     height = min(arr[left] , arr[right])
#     width = right - left

#     water = height * width

#     if water > max_water:
#         max_water = water

#     if arr[left] < arr[right]:
#         left = left + 1
#     else:
#         right = right - 1

# print("Maximum water :",max_water)                



# Sort Array of 0's 1's and 2's 
# Dutch national flag algorithm

arr = [2,0,2,1,1,0]

low = 0
mid = 0
high = len(arr) - 1

while mid <= high:
    if arr[mid] == 0:
        temp = arr[low]
        arr[low] = arr[mid]
        arr[mid] = temp

        low = low + 1
        mid = mid + 1

    elif arr[mid] == 1:
        mid = mid + 1
    else:
        temp = arr[mid]
        arr[mid] = arr[high]
        arr[high] = temp

        high = high - 1

print(arr)            




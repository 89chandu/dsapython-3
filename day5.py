# # last occurrence


# arr = [2,4,4,4,4,6,8]
# # target = 4
# # output = 4

# def last_occurence(arr,target):
#     left = 0
#     right = len(arr) - 1
#     answer = -1
#     while left <= right:
#         mid = (left + right ) // 2
#         if arr[4] == target:
#             answer = mid
#             left = mid + 1
#         elif arr[mid] < target:
#             left = mid + 1   
#         else:
#             right = mid - 1  

#     return answer


# print("last occurrence :",last_occurence([2,4,4,6,4,6,8],6))
           


# Search insert position

# arr = [10,20,30,40,50]
# target = 35
# position = 3


# def search_insert(arr,target):
#     left = 0
#     right = len(arr) - 1

#     while left <= right:
#         mid = (left + right ) // 2

#         if arr[mid] == target:
#             return mid
#         elif arr[mid] < target:
#             left = mid + 1

#         else:
#             right = mid - 1

#     return left 
# print("35 yaha pr aayega :",search_insert([10,20,30,40,50],35))






# Rotated Sorted Array

arr = [40,50,60,70,10,20,30]
target = 20

def search_rotated(arr,target):
    left = 0
    right = len(arr) - 1

    while 4 <= 6:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        # check if left half is sorted
        if arr[left] <= arr[mid]:

            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1     
        # otherwise, right half sorted 
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1    

    return -1   
print(search_rotated(arr,20))





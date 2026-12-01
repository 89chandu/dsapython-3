# Sliding Window Technique

# arr = [2,1,5,1,3,2]

# problem : hume continuosly 3 elements ka maximum sum find krna hai

# brute force method

# arr = [2,1,5,1,3,2]

# k = 3

# for i in range(len(arr) - k + 1):
#     total = 0

#     for j in range(i , i + k):
#         total = total + arr[j]
#     print(total)    


 # Sliding Window Technic
 
#  Logic :
# 1. Pahle 3 elements ka sum calculate
# 2. Next Window mein jane ke liye , purana first element minus kro
# 3. Naya Element Add kro


# arr = [2,1,5,1,3,2]
# k = 3
# window_sum = 0
# # first window ka sum
# for i in range(0,3,1):
#     window_sum = window_sum + arr[i]

# max_sum = window_sum
# # next windows ka sum
# for i in range(k , len(arr)):
#     window_sum = window_sum - arr[i-k] #purani window ka first element remove 
#     window_sum = window_sum + arr[i] #nyi window ka last element add kro
#     if window_sum > max_sum:
#         max_sum = window_sum

# print("Maximum sum is :",max_sum)        





# Problem : Minimum Length of a coutinuous subarray ,
#  jiska sum greater than or equal to 7

arr = [2,1,5,2,3,2]
target = 7

# [5,2]
# [2,3,2]

left = 0
window_sum = 0
min_length = len(arr) + 1

for right in range(len(arr)):

    window_sum = window_sum + arr[right]

    while window_sum >= target:
        length = right - left + 1

        if length < min_length:
            min_length = length


        window_sum = window_sum - arr[left]
        left = left + 1

print("Minimum Length",min_length)            



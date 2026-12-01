# Hashing 
# hashinig eke technic jisme data ko effficitly 
# ya search kiya jaa skta hai

# dictionary
# key-value pair 

# student = {
#     "name":"Rahul",
#     "age":20,
#     "course":"Python"
# }
# print(student["name"])

# students = [101,102,103,104,105]


# Hashing se problem solve :
# frequency Counter

# arr = [1,2,2,3,1,4,2]

# freq = {1:2,2 : 3 , 3:1 ,4:1  }

# for num in arr:

#     if num in freq:
#         freq[num] = freq[num] + 1
#     else:
#         freq[num] = 1

# print(freq)    



# Two Sum

# arr = [2,7,11,15]

# target = 9

# # Brute force

# for i in range(len(arr)):

#     for j in range(i+1,len(arr)):

#         if arr[i] + arr[j] == target:
#             print(arr[i],arr[j])



# Approach 2 : Using hashing

# arr = [2,7,11,15]
# target = 11

# seen = {}

# for num in arr:
#     remaining = target - num

#     if remaining in seen:
#         print(remaining,num)
#         break
#     seen[num] = True








# Two Pointers Technique

# isme hum array ke andr se 2 (indexes)pointers lekr , problem solve
# krte hai

# array reverse krna ?



# left :starting index
# right :last index
# arr = [1,2,3,4,5]
# left = 0
# right = len(arr) - 1

# while left < right:

#     temp = arr[left]
    
#     arr[left] = arr[right]
#     arr[right] = temp

#     left = left + 1
#     right = right - 1

# print(arr)    




# arr = [1,2,4,6,8,9]
# target = 10

# left = 0
# right = len(arr) - 1

# while left < right:

#     total = arr[left] + arr[right]

#     if total == target:
#         print(arr[left],arr[right])
#         break
#     elif total < target:
#         left = left + 1

#     else:
#         right = right - 1    





# # # Maximum Number Find Karna hai .

# # numbers = [12,45,7,89,34,67,78]

# # maximum = numbers[0]

# # for num in numbers:
# #     if num > maximum:
# #         maximum = num

# # print("Maximum number :",maximum)   

# # # time complexity : O(n)
# # # space complexity : O(1)




# # Calculate Sum 

# # numbers = [10,20,30,40,50]

# # total = 0

# # for num in numbers:
# #     total = total + num

# # print("Total Sum :",total)

# # time complexity : O(n) - linear time
# # space complexity : O(1) - auxillary space





# # Count Even and Odd

# numbers = [10,15,20,25,30,35,40]

# even_count = 0
# odd_count = 0

# for num in numbers:
#     if num % 2 == 0:
  
#         even_count = even_count + 1
#     else:
       
#         odd_count = odd_count + 1   

# print("Even numbers :",even_count)
# print("Odd Numbers :",odd_count)

# # time complexity : O(n) - linear time
# # space complexity : O(1) - auxillary space


# Linear search 

# Linear search ek searcj=hing algorithm hai : jisme list ke har element ko ek ek krke check 
# kiya jata hai , keeee wo target element ke bararab hai keenhi
# target element = jo element search kr rhe hai 


# numbers = [10,20,30,40,50,60]
# target = 30

# found_index = 1

# for i in range(len(numbers)):
#     if numbers[i] == target:
#         found_index = i
#         break

# # print(found_index != -1)
# if found_index != -1:
#     print("Found at index :",found_index) 
# else:
#     print("element not found in an array ")       



# time complexity :

# best case : O(1)
# average case : O(n)
# worst case : O(n)

# space complexity : O(1)



# Find The Second largest

numbers = [10,20,90,40,50,80,70,60]

largest = float("-inf")
second_largest = float("-inf")

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num

    elif num > second_largest and num < largest:
        second_largest = num    

if second_largest == float("-inf"):
    print("Second largest does not exist")  

else:
    print("Second Largest :",second_largest)    


#  



 


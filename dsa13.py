# Check Two Words Are Anagram Or not 

str1 = "care"
str2 = "race"

if len(str1) != len(str2):
    print("Not Anagram")
else:

    arr1 = list(str1)
    arr2 = list(str2)

    for i in range(len(arr1)):
        for j in range(0,len(arr1) - i -1):
            if arr1[j] > arr1[j + 1]:

                temp = arr1[j]
                arr1[j] = arr1[j+1]
                arr1[j+1] = temp

    for i in range(len(arr2)):
        for j in range(0,len(arr2) - i -1):
            if arr2[j] > arr2[j + 1]:

                temp = arr2[j]
                arr2[j] = arr2[j+1]
                arr2[j+1] = temp     

    if arr1 == arr2:
        print("Anagram")
    else:
        print("Not Anagram")                       

   



    





# Move All Zeros to End

arr = [0,1,0,3,12]

left = 0 

for right in range(len(arr)):

    if arr[right] != 0:

        temp = arr[left]
        arr[left] = arr[right]
        arr[right] = temp

        left = left + 1

print(arr)   





# left = 2

# right = 4

[0,1,0,3,12]

[1,3,12,0,0]

if arr[1] != 0:

    # 1 != 0

    # temp = arr[0] = 0
    # arr[left] = arr[1] = 1
    # arr[right] = 0

    # left = 1
    # arr[2] != =
    # 0 != 
    # 3 != 0

    temp = arr[1] = 0
    arr[left] = 3
    arr[right] = 0


    # 12 != 0


    temp = 0
    arr[left] = 12
    arr[right] = 0

    


































   
    




# [1,8,6,2,5,4,8,3,7]

left = 1
right = len(arr) - 1 = 8

max_water = 42

# 0 < 8:

height = min(1,7) = 1
width = 8 - 0 = 8

water = 1 * 8 = 8

8 > 0


1 < 7
left = 0 + 1 = 1



# 1 < 8

left = 1
right = 8

height = (8,7) = 7
widht  = 8 - 1 = 7

water = 7 * 7 = 49


8 < 7

right = 8 - 1 = 7



# left = 1
# right = 7

height = min(8,3) = 3
width = 7 - 1 = 6

water = 18


8 < 3

right = 7 - 1 = 6


# left = 1
# right = 6

height = min(8,8) = 8
widht = 6 - 1 = 5

water = 40

8 < 8

right = 6 - 1 = 5


# left = 1
# right = 5

height = min(8,4) = 4
widht = 4

water = 16

8 < 4 


right = 5 - 1 = 4













#  [0,0,2,1,1,2]

low = 0
mid = 0
high = 4

0 <= 5

2 == 0

2 == 1

temp = 2
arr[mid] = 0

arr[high] = 2

high = 5 - 1 = 4
















[0,0,2,1,1,2]

low = 0
mid = 0
high = 4


0 <= 4

0 == 0

temp = 0
arr[low] = 0
arr[mid] = 0

low = 1
mid = 1
high = 4

low = 2
mid = 2
high = 4

2 == 0

temp = 2
arr[mid] = 1
arr[mid] = 2

[0,0,1,1,2,2]









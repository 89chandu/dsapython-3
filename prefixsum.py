# Prefix sum kya hota hai ???

# prefix sum ek technique , hai jisme hum array ke elements ka 
# running sum calculate karte hai aur store krte hai

arr = [2,4,6,8,10]

# prefix sum array : [2,6,12,20,30]

prefix = []

total = 0

for num in arr:
    total = total + num
    prefix.append(total)

print(prefix)    



# prefix = [2,6,12,20,30]
# total = 0

# num = 2
# total = 0 + 2 = 2

# num = 4
# total = 2 + 4 = 6

# num = 6
# total = 6 + 6 = 12

# num = 8

# total = 12 + 8 = 20

# num = 10
# total = 20 + 10 = 30




arr = [2,4,6,8,10]

# find the sum of elements from index 1 to 3

prefix = []
total = 0

for num in arr:
    total = total + num
    prefix.append(total)

left = 1
right = 3   

if left == 0:
    answer = prefix[right]
else:
    answer = prefix[3] - prefix[0]

print("Range Sum :",answer)        



# prefix = [2,6,12,20,30]

# left = 1
# right = 3

# # left == 0 false

# answer = 20 - 2 = 18



# Practice : multiple range sum quries

# index 0 to 2
# index 1 to 4
# index 2 to 5

# backTracking Kya  hai ???

# backtracking ek technique hai jisme hum 
# 1. ek choice lete
# 2. us choice ko explore krte hai
# 3. agar aage solution milta hai to aage badhte hai
# 4. wapas aakr dusri choice try karte hai 

# arr = [1,2,3]
# problem : iske kitne possible subsets hum bna skte hai ??

# []
# [3]
# [2]
# [1]
# [2,3]
# [1,3]
# [1,2]
# [1,2,3]

def subsets(arr,index,current):
    # base case
    if index == len(arr):
        print(current)
        return
    # choose : include current element
    current.append(arr[index])

    # explore
    subsets(arr,index+1,current)

    # undo : remove current element
    current.pop()

    #explore : exclude current element
    subsets(arr,index+1,current) 

arr = [1,2,3]
subsets(arr,0,[])


# What is Rate in a Maze ?

# Man lo ek Chuha , maze ke andar fas hua hai ,
# jo kee starting point se destination tak phichna hai 


# 1 = rasta khula hai
# 0 = rasta band hai
# rat sirf right aur down move kar skta hai
# hume destination path find karna hai



maze = [
    [1,0,0,0],
    [1,1,0,1],
    [0,1,0,0],
    [1,1,1,1]
    ]

# starting position : (0,0)
# destination : (3,3)


def solve_maze(maze,row,col):

    n = len(maze)

    # Destination Reached
    if row == n - 1 and col == n - 1:
        return True

    # invalid postition
    if row >= n or col >= n or maze[row][col] == 0:
        return False

    # Mark Visited
    maze[row][col] = 0

    # Move Right
    if solve_maze(maze,row,col+1):
        return True

    # Move Down
    if solve_maze(maze,row+1,col):
        return True

    # Backtracking
    maze[row][col] = 1

    return False




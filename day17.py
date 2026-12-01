# # Tower Of Hanoi (using recursion)

# # Problem : hume disk ko source rod se destination rod 
# # par shift karna hota hai
# # using Auxilary rod

# # three important rules :

# # 1.ek bar me kewal ek disk move ho sakti hai
# # 2.Badi Disk ko  , chhoti disk ke upar nhi rakh skte hai
# # 3.Sabhi Disk ko Source se Destination Rod par shift krna hai 




def tower_of_hanoi(n , source , auxiliary , destination):

    # base case
    if n == 1:
        print("Move disk 1 from ", source , "to" , destination)
        return

    # move n - 1 disk from sourse to aux
    tower_of_hanoi(n-1,source , destination,auxiliary)

    # move largest disk to destination
    print("Move disk",n,"from",source,"to",destination)


    # move n - 1 disk from aux to destination
    tower_of_hanoi(n - 1, auxiliary , source , destination)


tower_of_hanoi(3,"A","B","C")    





def hanoi(n,a,b,c):

    if n == 1:
        print(a , "to" , c)
        return

    hanoi(n-1 , a , c ,b)

    print(a , "to" ,c)

    hanoi(n - 1 , b , a , c)


    # a = source rod (jaha se disk uthana hai)
    # b = auxillary (remporary rod)
    # c = destination (jaha disk pahuchana hai)





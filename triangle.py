print("left angle Triangle")
for i in range(1, 5 + 1) :
    for j in range(i) :
        print("*", end=" ")
    print()


print("right angle Triangle")
for i in range(1, 5 + 1):
    for j in range(5 - i):
        print(" ", end=" ") 
    for k in range(i):
        print("*", end=" ")  
    print()  








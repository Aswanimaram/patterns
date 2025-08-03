* 
* * 
* * * 
* * * * 
n=int(input())
for i in range(n):
    for j in range(n):
        if j<i+1:
            print("*",end=" ")
    print()

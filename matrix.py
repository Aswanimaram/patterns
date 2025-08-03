n=int(input())
x=int(input())
count=0
for _ in range(n):
    row=input()
    for ch in row:
        if ch.isdigit()and int(ch)==x:
            count+=1
print(count)

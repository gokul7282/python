print("enter the number")

arr=list(map(int, input().split()))
m=arr[0]
for i in arr:
    if i<m:
        m=i
print(m)
print(min(arr))
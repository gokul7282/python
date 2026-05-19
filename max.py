print("enter the array")

arr=list(map(int,input().split()))

m=arr[0]

print(arr)
for i in arr:
     if i>m:
        m=i
print("max is")
print(m)

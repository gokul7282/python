print(" enter the numbers")
arr=list(map(int ,input().split()))
largest =arr[0]
second = arr[0]
for i in arr:
    if i>largest:
        second=largest
        largest=i
    elif i>second and i!=largest:
        second=i

print(second)

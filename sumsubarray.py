n = int(input())
a = list(map(int, input().split()))

max_sum = a[0]
cur_sum = 0

start = 0
end = 0
temp = 0

for i in range(n):

    cur_sum = cur_sum + a[i]

    if cur_sum > max_sum:

        max_sum = cur_sum
        start = temp
        end = i

    if cur_sum < 0:

        cur_sum = 0
        temp = i + 1

print("Max =", a[end])

print("Arr =", end=" ")

for i in range(start, end + 1):

    print(a[i], end=" ")


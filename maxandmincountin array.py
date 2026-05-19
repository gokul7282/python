n = int(input())

a = list(map(int, input().split()))

d = {}

for i in a:

    if i in d:
        d[i] += 1
    else:
        d[i] = 1

for i in d:

    print(i, ":", d[i])

max_e = a[0]
min_e = a[0]

for i in d:

    if d[i] > d[max_e]:
        max_e = i

    if d[i] < d[min_e]:
        min_e = i

print(max_e, min_e)
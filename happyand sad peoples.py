n = int(input())
k = int(input())

happy = n
sad = 0

for i in range(k):

    new_happy = int(happy * 0.30 + sad * 0.50)

    new_sad = int(happy * 0.70 + sad * 0.50)

    happy = new_happy
    sad = new_sad

print(happy, sad)
print("enter the number should be reversed")

num=int(input(" "))
tempt=num
rev =0

while num>0:
    digit=num%10
    rev=rev*10+digit
    num=num//10
if tempt==rev:
    print("paldrome")
    print(tempt)
else:
    print("not paldrome")
    print(tempt)
print("enter the number")
n=int(input())
tempt =n
sum=0

while(n>0):
    digit=n%10
    sum=sum+(digit**3)
    n=n//10
if sum== tempt:
    print("ARMSTRONG_NUMBER")
    print(sum)
else:
    print("not ARMSTRONG_NUMBER")
    print(sum)

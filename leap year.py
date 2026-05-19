print("Enter The Leap year")
n=int(input())
if n%400==0 or (n%4==0 and n%100!=0):
    print(n)
    print("leap year")
else:
    print(n)
    print("not leap year")
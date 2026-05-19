print("enter the Discount amount")
n=int(input())
d=0

if n<1000:
    d=n*5/100
elif n>=1000 and n<5000:
    d=n*10/100
elif n>=5000:
    d=n*15/10

print("final payable amount after the discount is")
dsa=n-d
print(dsa)
print(f"{dsa:.2f}")
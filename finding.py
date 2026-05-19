print("enter the distance")
d=int(input( ))
print("enter the time")
t=int(input( ))


if t >0 and t<=60:
    s=d/t*18/5
    print(f"{s:.2f}")
else:
    print("error")

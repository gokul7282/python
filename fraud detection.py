n=int(input())
d={}
for i in range(n):
    s,r ,a,t=input().split()
    t=int(t)
    key=s+r+str(a)
    if key in d and t-d[key]<=60:
        print(s,r,a,t)
    d[key]=t
import math
n=int(input("enter n value"))
sum=0
org=n
while n>0:
    r=n%10
    sum=sum+math.pow(r,3)
    n=n//10
if sum==org:
    print("ARMSTONG")
else :
    print("NOT A ARMSTRONG")

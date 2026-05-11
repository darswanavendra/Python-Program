n=int(input("enter n value"))
sum=0
org=n
while n>0:
    r=n%10
    sum=sum*10+r
    n=n//10
if org==sum:
    print("palindrome")
else :
    print("Not a palindrome")

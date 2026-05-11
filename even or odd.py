n=int(input("enter n number"))
org=int(input("enter org number"))
rem=int(input("enter rem number"))
s=int(input("enter s number"))
s=0
while(n>0):
    rem= n%10
    s=s*10+rem
    n/10
if(s==org):
      print("it is palindrome")
else:
    print("it is  not palindrome")
    

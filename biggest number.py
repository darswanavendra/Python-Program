import math
n=int(input("enter n value"))
if(n<0):
      print("negative numbers are not squares")
else :
    root =math.isqrt(n)
    if root*root ==n:
      print( "n is perfect square")
    else :
      print("n is not a perfect square")
      
    

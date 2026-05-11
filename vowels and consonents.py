s=input("enter a line of text")
vowels=cons=digits=0
for ch in s:
    if ch.lower() in "aeiou" :
        vowels+=1
    elif ch.isalpha() :
        cons+=1
    elif ch.isdigit() :
        digits=digits+1
print("vowels :{}\n consonants :{}\ndigits :{}.format(vowels,cons,digits)")

import random
rand=random.randint(1,100)
count=0
n=0
while rand!=n:
    n=int(input("Enter a number:"))
    count=count+1
    if n>rand:
        print("entered number is too high")
    elif n<rand:
        print("entered number is too low")  
    else:
        print("yay! you got it ")
        print("You guessed in",count,"attempts")
        break
    

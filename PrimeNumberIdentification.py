from math import sqrt
n=int(input("Enter the number u want to check if is prime number or not..."))
if ( n > 1):
    for i in range(2,int(sqrt(n))+1):
        if n % i == 0:
            print("The number is not a prime number")
            break
    
    else:
        print("The number is a prime number")
else:
    print("It is not a prime number")
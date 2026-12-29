def prime(n):
    for i in range(2, n):
        if n % i == 0:
            return 0
    return 1

n = int(input("enter a number:"))
if prime(n):
    print(n,"is a prime number")
else:
    print(n,"is not a prime number")
print("This is charan 25331A05K9")
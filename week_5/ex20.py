def fib(n):
    a=0
    b=1
    print(a)
    print(b)
    for i in range(n-2):
        c=a+b
        print(c, " ")
        a=b
        b=c

a=int(input("enter number of terms:"))
fib(a)
print("This is charan 25331A05K9")
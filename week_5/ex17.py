print("--using recursion--")
def fact(n):
    if(n==1):
        return 1
    else:
        return n*fact(n-1)

a=int(input("enter a number:"))
result=fact(a)
print(result)

def fact1(n):
    count=1
    for i in range(1,n+1):
        count=count*i
    print(count)
print("--using iteration--")
b=int(input("enter a number:"))
fact1(b)
print("This is charan 25331A05K9")
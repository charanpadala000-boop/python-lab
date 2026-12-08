p=float(input("enter principle amount:"))
r=float(input("enter rate of intrest:"))
t=int(input("time period required to return the money(years):"))
ci=p*(1+r/100)**t-p
print("--Details--")
print("principle amount:",p )
print("rate of intrest:",r)
print("time period(years):",t)
print("compound intrest:",ci)
total=p+ci
print("total amount after the time:",total)
print("This is charan 253331A05K9")
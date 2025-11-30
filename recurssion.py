def recurssion(n,rev=0):
    if n==0:
        return rev
    id=n%10
    rev=(rev*10)+id
    n=n//10
    return recurssion(n,rev)
print(recurssion(123))

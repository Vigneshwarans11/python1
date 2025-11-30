'''def rev(n,r=0):
    if n==0:
        return r
    b=n%10
    r=(r*10)+b
    n=n//10
    return rev(n,r)
        
print(rev(147))'''


'''def inte(a,i=0):
    if i==len(a):
        return ''
    elif type(a[i])==int:
        print(a[i]) 

    i=i+1    
    return inte(a,i)

b=eval(input("Enter your list:"))
print(inte(b))'''

'''def inte(a, i=0):
    if i == len(a):
        return
    elif type(a[i]) == int:
        print(a[i])
    return inte(a, i + 1)

b = eval(input("Enter your list: "))
inte(b)'''

n = int(input())
integer_list = list(map(int, input().split()))
print(integer_list)
print(tuple(integer_list))
print(hash(t))
    





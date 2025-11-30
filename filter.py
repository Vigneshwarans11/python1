'''even=lambda num:num%2==0
var=filter(even,range(1,40))
print(list(var))
'''
'''pal=lambda a:a[::-1]==a
print(list(filter(pal,['madam','sdk','wow','jayaj'])))

al=lambda b:b[::-1] if b==b[::-1] else b
print(al('hit'))'''


'''def prime(b):
    for i in range(2,b):
        if b%i==0:
            return False
    else:
        return True

var=filter(prime,range(1,100))
print(list(var))'''

#generator and 
'''a=['sdk','madam','santh','wow']
def pal(b):
    for i in b:
        if i==i[::-1]:
            yield i
print(list(pal(a)))'''

def fact(n):
    for i in range(1,n):
        if i==1:
            yield 1
    else:
        yield i*fact(n)
            
print(list(fact(4)))

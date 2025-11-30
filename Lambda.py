'''a=lambda num:num%2==0
print(a(4))'''

'''a=lambda num:num**2 if num**2==0 else num**3
print(a(15))'''

'''a=lambda num:num[::-1]
print(a('vignesh'))

a=lambda num: 'u' for i in a if 'u' in i a[i] else 'u'
print(a('arun'))'''


##
'''rev=lambda a:a[::-1] if type(a)==str else a
print(rev('sdk'))

check=lambda n:n**2
print(check(7))

b=lambda c:c**2
print(b(7))

a=lambda b:'even' if b%2==0 else 'odd'
print(a(7))'''

'''a=lambda b,c,d,e=0,f=0:b+c+d+e+f
print(a(5,6,7,9))'''

'''a=lambda b:b.index('n') if 'n' in b else 'n'
print(a('abishake'))'''

'''a=lambda b:b[::-1] if type(b) in (str,list) else b
print(a('dinesh'))'''

'''a=lambda b:[x[::-1] if type(x)==str else x for x in b[::-1]]
print(a(['sdk','arun','jaya','shake']))'''

#map
'''a='hi hello how are you'
b=a.split()
var=lambda num:len(num)
out=map(var,b)  
print(list(out))'''

##

'''a='hi hello how are you'
l=lambda word:len(word)
length=map(l,a.split())
print(list(length))'''

'''a=[1,2,3,4,5]
b=lambda n:n**2
print(list(map(b,a)))'''

'''s='good morning'
e=lambda n:[n,len(n)]
print(dict(map(e,s.split())))'''

'''a=[2,4,7,3,0,9,1]
b=lambda n:1 if (n==0 or n==1) else n*b(n-1)
print(list(map(b,a)))'''

#filter
'''even=lambda num:num%2==0
var=filter(even,range(1,100))
print(list(var))'''


'''a= lambda num:num==num[::-1]
var=filter(a,['vignesh','mom','malayalam'])
print(list(var))'''

'''a=lambda num:type(num)==str
var=filter(a,[1,2,'vicky'])
print(list(var))'''

'''a=lambda num:'a'<=num<='z'
var=filter(a,'VmomV')
print(list(var))'''


'''def prime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    else:
        return True
var=filter(prime,range(1,100))
print(list(var))'''


#generator function

'''def sam():
    print('hi')
    yield 1
    print('bye')
    yield 2
print(list(sam()))'''


'''def a1():
    a=[1,2,1.2,3,3.3,5]
    for i in a:
        if type(i)==float:
            yield i
print(list(a1()))'''


'''def ak():
    a=['mom','vicky','malayalam']
    for i in a:
        if i == i[::-1]:
            yield i
print(list(ak()))'''

def fact():
    fa=1
    for i in range(1,10):
        f=f*1
    return f
def sam():
    for i in range(1,100):
        yield i 
print(list(fact()))
    



            






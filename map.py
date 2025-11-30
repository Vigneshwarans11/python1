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

a=[2,4,7,3,0,9,1]
b=lambda n:1 if (n==0 or n==1) else n*b(n-1)
print(list(map(b,a)))



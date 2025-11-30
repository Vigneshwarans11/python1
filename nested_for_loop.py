'''for i in range(1,5):
    for j in range(1,5):
        print(i,j)
    print()'''

'''a="i love myself"
b=a.split()
c={}
for i in b:
    if i not in c:
        c[i]=len(i)
print(c)'''

'''a="i love myself"
b=a.split()#['i','love',',myself']
c={}
count=0
for i in b:
    for j in i:
        count=count+1
    c[i]=count
print(c)'''

a="python is easy"
b=a.split()
c={}
count=0
for i in b:
    for j in i:
        if j in 'aeiouAEIOU':
            count=count+1
            c[i]=[i,count,i[::-1]]
print(c)

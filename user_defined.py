'''def addi():
    a=int(input("A: "))
    b=int(input("B: "))
    print(a+b)

addi()'''

'''def diff():
    a=int(input("A: "))
    b=int(input("B: "))
    print(abs(a-b))

diff()'''

'''def mul():
    a=int(input("A: "))
    b=int(input("B: "))
    print(a*b)

mul()'''

#wap to extract all the lowercase character from string using function
'''def extr():
    a=input("Enter your string :")
    b=""
    for i in a:
        if 'a'<=i<='z':
            b=b+i
    print(b)

extr()'''

#Question
'''def rev():
    a='hi hello where are you'
    b=a.split()
    c=list(reversed(b))
    print(c)
    d=" ".join(c)
    print(d)
rev()'''

# max num in a list
'''def maxi():
    a=eval(input("enter list of numbers :"))
    print(max(a))
maxi()'''

'''def exd(a):
    d=[]
    for i in a:
        count=i.count(".")
        print(count)
        b=i.index(".")
        if count==1:
            e=''
            for j in range(b+1,len(i)):
                e=e+i[j]
            d.append(e)
        elif count>1:
            e=''
            f=i.index(".",b+1,len(i))
            for k in range(f+1,len(i)):
                e=e+i[k]
            d.append(e)
    print(d)    
a=['amazon.com','qspider.in','www.python.pdf']
exd(a)'''

'''def exd(a):
    d=[]
    for i in a:
        b=i.split(".")
        d.append(b[-1])
    print(d)    
a=['amazon.com','qspider.in','www.python.pdf']
exd(a)'''

#question

'''def vo():
    a=input("enter your string :")
    b=""
    for i in a:
        if i in 'AEIOUaeiou':
            b=b+i
    return b
vow=vo()
print(vow)'''

#question

'''def sdk():
    a='aaabccdeab'
    b=''
    c=''
    for i in a:
        if i not in b:
            b=b+i
    for j in b:
        count=0
        for k in a:
            if j==k:
                count+=1
        c=c+j+str(count)
    return c
print(sdk())'''

'''def sdk():
    a='aaabccdeab'
    b=''
    for i in a:
        if i not in b:
            count=0
            for j in a:
                if i==j:
                    count+=1
            b=b+i+str(count)
    return b
print(sdk())'''

#question even odd arrangement

'''def jaya():
    a='127346'
    even=''
    odd=''
    for i in a:
        if int(i)%2==0:
            even+=i
        else:
            odd+=i
    return even+odd

print(jaya())'''

#calculator

def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def inp():
    a=int(input("A: "))
    b=int(input("B: "))
    return a,b
print("1-->add,2-->sub,3-->mul,4-->div")
            
            

'''def add ():
    a=10
    b=20
    return a+b
print(add())'''

'''def vowl():
    a='apple'
    vow=''
    for i in a:
        if i in 'AEIOUaeiou':
            vow = vow + i
    return vow
print(vowl())'''

'''def concat():
    a='aaabccdefab'
    b=''
    c=''
    for i in a:
        if i not in b:
            count =0
            for j in a:
                if i==j:
                    count =count +1
            b+=i+str(count)
        return b
print(concat())'''


'''def func():
    a='aaabcdefab'
    b=''
    c=''
    for i in a:
        if i not in b:
            b=b+i
            for i in b:'''


'''def extract():
    a='127346'
    even=''
    odd=''
    for i in a:
        if int (i)%2==0:
            even =even+i
        else:
             odd=odd+i
    return even+odd
print(extract())'''


'''def add(a,b):
    return a+b
print(add(2,3))'''

def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b















#wap to check whether list is homo or hetero
'''a=eval(input("enter list: "))
is_hetero=False
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if type(a[i])!=type(a[j]):
            is_hetero=True
            break
    if is_hetero:
        break
if is_hetero:
    print("list is hetero")
else:
    print("list is homo")'''

#wap guess the number
'''import random
a=random.randint(1,100)
while True:
    b=int(input("Enter guess: "))
    if a==b:
        print('number is matched')
        break
    elif b>a:
        print(f"{b} is higher than guess")
    else:
        print(f"{b} is lower than guess")'''

#wap to print all odd numbers
'''n=int(input())
for i in range(1,n+1):
    if i%2==0:
        continue
    print(i)'''

#wap to print all small letters in the string
'''a=input("enter string :")
for i in a:
    if 'A'<=i<='Z':
        continue
    print(i)'''

#wap to get the following output
'''a=input("enter your sentence: ")
b=a.split()
d={}
for i in b:
    c=0
    for j in i:
        c=c+1
    d[i]=c
print(d)'''

#wap to get the following output
'''a=input("enter your sentence: ")
b=a.split()
d={}
for i in b:
    c=0
    for j in i:
        if j in 'aeiouAEIOU':
            c=c+1
    d[i]=[i,c,i[::-1]] 
print(d)'''

#wap to get the following output
'''a=[100,200,350,400]
b=[]
sum=0
for i in a:
    sum=sum+i
for j in a:
    b.append(sum-j)
print(b)  '''

#wap to get the following output
'''a=[100,200,350,400]
b=[]
for i in a:
    sum=0
    for j in a:
        sum=sum+j
    b.append(sum-i)
print(b)'''

#wap to get the following output
a=list(input("enter your string: "))
b=[]
for i in a:
    if i not in b:
        b.append(i)
c=''        
for j in b:
    count=0
    for k in a:
        if j==k:
            count+=1
    c=c+j+str(count)
print(c)    
            
        
            

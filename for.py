'''for i in {'name':123,'1d':345}:
    print(i)'''

#wap to print all the integers present in a list
'''for i in ['d','s',1,2,3,4,102,'h',45,'d']:
    if type(i)==int:
        print(i)'''

#wap to find the length of the tuple without len function
'''count=0
for i in (1,2,3,4,5,6,7,8):
    count=count+1
print(count)'''    

#wap to print even number in the list
'''for i in [1,2,34,32,23,17,31,23,46]:
    if i%2==0:
        print(i)'''
        

#wap to extract even number in the list
'''a=eval(input("Enter your list :"))
b=[]
for i in [1,2,34,32,23,17,31,23,46]:
    if i%2==0:
        b.append(i)
print(b)'''

#wap to remove duplicates in the list
'''a=eval(input("Enter your list :"))
for i in range(len(a)):
    j=i+1
    while j<len(a):
        if a[i]==a[j]:
            a.pop(j)
        j+=1
print(a)'''

#wap to remove duplicates in the list
'''a=eval(input("Enter your list :"))
b=[]
for i in a:
    if i not in b:
        b=b+[i]
print(b)'''

#wap to reverse a string without using slicing
'''a=input("Enter your string :")
b=''
for i in range(-1,-(len(a)+1),-1):
    b=b+a[i]
print(b)'''

#wap to reverse a string without using slicing
'''a=input("Enter your string :")
b=''
for i in a:
    b=i+b
print(b)'''

#wap to exract all the key value pairs from the dictionary only if the keys are of string datatype and values are integers
'''a=eval(input("enter your dictionary:"))
b=[]
for i in a:
    c=[]
    if type(i)==str and type(a[i]):
        c.extend([i,a[i]])
        b.append(c)
print(b)'''

#wap to exract all the key value pairs from the dictionary only if the keys are of string datatype and values are integers
'''a=eval(input("enter your dictionary:"))
c={}
for i in a:
    if type(i)==str and type(a[i]):
        c[i]=a[i]
print(c)'''


#wap to exract all the key value pairs from the dictionary only if the keys and values are same 
'''a=eval(input("enter your dictionary:"))
for i in a:
    if i==a[i]:
        print(i,':',a[i])'''

#wap to get the following output using len function ip--'power star' op--{'power':5,'star':4}
'''a=input("enter your value: ")
b=a.split(',')
c={}
for i in b:
    c[i]=len(i)
print(c)'''

#wap to get the following output using len function ip--'power star' op--{'power':'rewop','star':'rats'}
'''a=input("enter your value: ")
b=a.split()
c={}
for i in b:
    c[i]=i[::-1]
print(c)'''

#wap to get the following output using len function ip--'power star' op--{'power':'rewop','star':'rats'}
'''a=input("enter your value: ")
b=a.split()
c={}
for i in b:
    d=''
    for j in i:
        d=j+d
    c[i]=d       
print(c)'''

#wap to get the frequency of string in dictionary
a=input("enter the string: ")
c={}
for i in a:
    if i in c:
        c[i]=c[i]+1
    else:
        c[i]=1
print(c)


    
    
    
    
    

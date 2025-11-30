#wap to print n natural number
'''n=int(input("Enter a natural number :"))
i=1
while i<=n:
    print(i)
    i+=1'''
#wap to print multiplication table for n
'''n=int(input("Enter a number :"))
i=1
while i<=10:
    print(f"{n}*{i}={i*n}")
    i+=1'''

#wap to print sum of n natural number
'''n=int(input("Enter a number :"))
i=1
sum=0
while i<=n:
    sum=sum+i
    i+=1
print(sum)'''

#wap to print product of n natural number or factorial
'''n=int(input("Enter a number :"))
i=1
product=1
while i<=n:
    product*=i
    i+=1
print(product)'''

#wap to print all the characters of a string
'''n=input("Enter your string :")
i=0
while i<len(n):
    print(n[i])
    i+=1'''

#wap to print all characters present at even index of a string

'''n=input("Enter your string :")
i=0 
while i<len(n):
    print(n[i])
    i+=2'''

#wap to extract all the lowercase characters present in a string
    
'''a=input(" Enter your string :")
low=''
i=0
while i<len(a):
    if 'a'<=a[i]<='z':
        low=low+a[i]
    i+=1
print(low)'''

#wap to extract all the vowels characters present in a string
    
'''a=input(" Enter your string :")
low=''
i=0
while i<len(a):
    if a[i] in 'AEIOUaeiou':
        low=low+a[i]
    i+=1
print(low)'''
          
#wap to toggle a string
'''a=input(" Enter your string :")
low=''
i=0
while i<len(a):
    if 'a'<=a[i]<='z':
        low=low+chr(ord(a[i])-32)
    else:
         low=low+chr(ord(a[i])+32) 
    i+=1
print(low)'''


#wap user input into list

#wap to reverse the given number
'''a=input(" Enter your number :")
l=''
i=-1
while i>=-(len(a)):
    l=l+a[i]
    i=i-1
print(l)'''

#wap to reverse the given number
'''a=int(input(" Enter your number :"))
rev=0
while a!=0:
    l=a%10
    rev=(rev*10)+l
    a=a//10
print(rev)'''

#wap to sum the digit of the number
'''a=int(input(" Enter your number :"))
sum=0
while a!=0:
    l=a%10
    sum=sum+l
    a=a//10
print(sum)'''

#wap to extract all the integers present in a list at odd index(single digit)
'''a=eval(input("Enter you list :"))
s=''
i=1
while i<len(a):
    if 48<=ord(str(a[i]))<=57:
        s=s+str(a[i])
    i=i+2
print(s)'''

#wap to extract all the integers present in a list at odd index (single digit)
'''a=eval(input("Enter you list :"))
s=0
i=1
while i<len(a):
    if 48<=ord(str(a[i]))<=57:
        s=s*10+a[i]
    i=i+2
print(s)'''

#wap to extract all the integers present in a list at odd index
'''a=eval(input("Enter you list :"))
s=''
i=1
while i<len(a):
    if type(a[i])==int:
            s=s+str(a[i])
    i=i+2
print(s)'''

#wap to check whether the number is prefect or not
'''a=int(input("Enter your number :"))
i=1
sum=0
while i<a:
    if a%i==0:
        sum=sum+i
        print(i)
    i+=1    
print(sum)'''

#wap to check whether the number is prime or not
'''a=int(input("Enter a number :"))
count=0
i=1
while i<=a:
    if a%i==0:
        count+=1
    i+=1
if count<=2:
    print(f"{a} is a prime number")
else:
    print(f"{a} is not a prime number")'''

#wap to check whether the number is armstrong or not
a=int(input("Enter a number :"))
temp=a
b=len(str(a))
s=0
while a!=0:
    L=a%10
    s=s+(L**b)
    a=a//10
if s==temp: 
    print("it is armstrong number")
else:
    print("not a armstrong number")
    

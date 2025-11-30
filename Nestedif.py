#wap to login for instagram
'''a='sdk007'
b='1234567'
username=input("Enter username :")
if username==a:
    password=input("Enter Password :")
    if password==b:
        print("login done")
    else:
        print("invalid password")
else:
    print("username not found")'''

#Wap to print the middle value of a list only if it is string
'''a=eval(input("Enter your list:  "))
if len(a)%2==1:
    if type(a[len(a)//2])==str:
        print(a[len(a)//2])
    else:
        print("middle value is not string")
else:
    print("List does not have middle value")'''
    
#wap to check whether the character is vowel or consonant
'''a=input("Enter a character :")
if 'a'<=a<'z' or 'A'<=a<='Z':
    if a in ['a','e','i','o','u','A','E','I','O','U']:
        print("Vowel")
    else:
        print("consonent")
else:
    print("character is not alphabet")'''

#wap to print the value as it is only if the length of the value is even
'''a=eval(input("Enter a value :"))
if type(a) in [str,list,tuple]:
    if len(a)%2==0:
        print(a)
    else:
        print("length is not even")
else:
    print("your value doesn't have length")'''

#wap to print the last value of a list only if it is palindrome string starting with vowel
'''a=eval(input("Enter a list :"))
if type(a[-1])==str:
    if a[-1]==a[-1][::-1]:
        if a[-1][0] in 'aeiouAEIOU':
            print(a[-1])
        else:
            print("not starting with vowel")
    else:
        print("not palindrome")
else:
    print("last value is not string")'''
    
             
#wap to print the reversed string only if it is starting with a vowel and if it consist of middle character
'''a=input("Enter your string :")
if a[0] in 'AEIOUaeiou':
    if len(a)%2==1:
        print(a[::-1])
    else:
        print('no middle character')
else:
    print('not starting with vowel')'''

#wap to print middle character of the given string only if it is upper
a=input("Enter your string :")
if len(a)%2==1:
    if 65<=ord(a[len(a)//2])<=90:
        print(a[len(a)//2])
    else:
        print("middle character is not upper")
else:
    print("string does not contain middle value")

#wap to print middle character of the given string only if it is digit
'''a=input("Enter your string :")
if len(a)%2==1:
    if '0'<=a[len(a)//2]<='9':
        print(a[len(a)//2])
    else:
        print("middle character is not digit")
else:
    print("string does not contain middle value")    '''







    

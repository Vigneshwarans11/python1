'''
#multiple of 10

a=int(input("Enter the input"))
if(a%10==0):
    print("Given number is multiple of 10")
else:
    print("Not multiple of 10")'''

'''

#eligible to vote:

a=int(input("enter the input of age"))
if(a>18):
    print("eligible to vote")
else:
    print("not eligible")'''


'''#middle value available or not
a=eval(input ("Enter the List"))
if(len(a)%2==1):
    print("available")
else:
    print("not")'''


'''text=input("Enter the Text:")
if text==text[::-1]:
    print("it is a palindrome")
else:
    print("not a palindrome")'''


'''num=int(input("Enter the number"))
if(num<0):
    print("negative")
else:
    print("positivee")'''



'''num=int(input("Enter the number:"))
if(num%2==0):
    print("even")
else:
    print("odd")'''

'''data=eval(input("enter the datatype"))
if type(data)==type(list,dict,set):
    print("mutable")
else:
    print("immutable")'''

'''a=int(input("enter the text:"))
if(a%3==0 and a%5==0):
    print("Fizzbuzz")
elif(a%3==0):
    print("fizz")
elif(a%5==0):
    print("buzz")
else:
    print("it is not a multiple of 3&5")'''


'''a=int(input("enter the mark:"))
if(a>90):
    print("A")
elif(a>75 and a<=90):
    print("B")
elif(a>35 and a<=75):
    print("C")
else:
    print("Fail")'''

a=int(input("enter the temp:"))
if(a>=40):
    print("Very Hot")
elif(a>=30 and a<=39):
    print("Hot")
elif(a>=20 and a<=29):
    print("Warm")
elif(a<20):
    print("Cold")





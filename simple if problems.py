'''#to check whether the given integer is multiple of 3
a=int(input("Enter a number : "))
if a%3==0:
    print(f"yes, {a} is multiple of 3")'''

'''#to check whether the given character is digit or not
a=input("enter a character : ")
if 48<=ord(a)<=57:
    print (f"yes buddy, {a} is a digit")'''

'''#to check whether the given character is digit or not
a=eval(input("enter a character : "))
if 0<=a<=9:
    print (f"yes buddy, {a} is a digit")'''

'''#to check whether the data is single value data
a=eval(input("Enter data : "))
if type(a) in [int,float,complex,bool]:
    print(f" yooooo... {a} is single value data")'''


'''#to check whether the data is single value data
a=eval(input("Enter data : "))
if str(type(a)) in ["<class 'int'>","<class 'float'>","<class 'complex'>","<class 'bool'>"]:
    print(f" yooooo... {a} is single value data")  '''

'''#to check whether the given data is float
a=eval(input(" Enter a data : "))
if type(a)==float:
    print(f" Bro..... {a} is a float")'''

'''#to check whether the given data is float
a=input(" Enter a data : ")
if '.' in a:
    print(f" Bro..... {a} is a float")'''

'''#to check whether the given data is float
a=input(" Enter a data : ")
if a.count('.')==1 and a.replace('.','').isdigit():
    print(f" Bro..... {a} is a float")'''

'''#to check whether the last digit of a given number equal to 5
a=int(input("enter a Number bro...: "))
if a%10==5:
    print(" Bro.... the last digit of the given number equal to 5")'''


'''a=input("enter your favorite dish :")
if a=='biriyani':
    print(f" do you like chiken {a} or mutton {a}")
elif a=='pongal':
    print(f"{a}..... why bro... its very wrong bro")
elif a=='poori':
    print("brooo..... good one")
else:
    print("not bad..... not bad")'''
# to check upper case or lower case or digit or special character
'''a=input("Enter a character to check :")
if 'A'<=a<='Z':
    print("char is uppercase")
elif 'a'<=a<='z':
    print("char is lowercase")
elif '0'<=a<='9':
    print("char is digit")
else:
    print("char is special character")'''

#1 or 2 or 3 or more than 3 digit number
'''a=input("Enter a number: ")
if len(a)==1:
    print("it is single digit number")
elif len(a)==2:
    print("it is a two digit number")
elif len(a)==3:
    print("it is a three digit number")
else:
    print("it is more than three digit number")'''

#to check the given point is in which quadrant
'''x,y=int(input("Enter x: ")),int(input("Enter y: "))
if x>0 and y>0:
    print("point is in first Quad")
elif x<0 and y>0:
    print("point is in second Quad")
elif x<0 and y<0:
    print("point is in third Quad")
elif x>0 and y<0:
    print("point is in fourth Quad")
else:
    print("point is in axis or orgin")'''

#to find the greatest of 3 numbers
'''a,b,c=int(input("Enter A :")),int(input("Enter B :")),int(input("Enter C :"))
if a>b and a>c:
    print("A is greatest")
elif b>a and b>c:
    print("B is greatest")
else:
    print("C is greatest")'''


#question
'''a=input("Enter a character: ")
if 'A'<=a<='Z':
    print(a.lower())
elif 'a'<=a<='z':
    print(a.upper)
elif '0'<=a<='9':
    print(int(a)%3)
else:
    print(ord(a))'''

#question
'''a=input("Enter a character: ")
if 'A'<=a<='Z':
    print(chr(ord(a)+32))
elif 'a'<=a<='z':
    print(chr(ord(a)-32))
elif '0'<=a<='9':
    print(int(a)%3)
else:
    print(ord(a))'''

#28
'''a=int(input("Enter a number :"))
if a%3==0 and a%5==0:
    print("fizzbuzz")
elif a%5==0:
    print("buzz")
elif a%3==0:
    print("fizz")
else:
    print("Not divisible by 3 or 5")'''

#29
'''a=int(input("Enter the marks :"))
if a>90:
    print("A")
elif a>75:
    print("B")
elif a>35:
    print("c")
else:
    print("Fail")'''

#30
'''a=int(input("enter degree :"))
if a>=40:
    print("very hot")
elif a>=30:
    print("hot")
elif a>=20:
    print("warm")
else:
    print("cold")'''


#to check the given point is in which quadrant
'''x,y=map(int,input("Enter x and y separated by space :").split())
if x>0 and y>0:
    print("point is in first Quad")
elif x<0 and y>0:
    print("point is in second Quad")
elif x<0 and y<0:
    print("point is in third Quad")
elif x>0 and y<0:
    print("point is in fourth Quad")
else:
    print("point is in axis or orgin")'''


#to check the given point is in which quadrant
'''x,y=input("Enter x and y separated by space :").split()
x=int(x)
y=int(y)
if x>0 and y>0:
    print("point is in first Quad")
elif x<0 and y>0:
    print("point is in second Quad")
elif x<0 and y<0:
    print("point is in third Quad")
elif x>0 and y<0:
    print("point is in fourth Quad")
else:
    print("point is in axis or orgin")'''
    



                                                        
                                                        

        

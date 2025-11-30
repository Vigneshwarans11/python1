'''(#)char=input("enter the character:")
if('A'>=char<='Z'):
    print("Uppercase")
elif('a'>=char<='z'):
    print("lowercase")
elif(type(char)==int):
    print("digit")
else:
    print("special character")'''


'''num=input("enter the value:")
if(len(num)==1):
    print("single digit")
elif(len(num)==2):
    print("double digit")
elif(len(num)==3):
    print("three digit")
else:
    print("more than 3 digit")'''

percent=int(input("enter the percent:"))
if(percent>0 and percent<=25):
    print("1st quadrent")
elif(percent>=26 and percent<=50):
    print("2nd quadrent")
elif(percent>=51 and percent<=75):
    print("3rd quadrent")
elif(percent>=76 and percent<=100):
    print("4th quadrent")


    

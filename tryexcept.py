'''try:
    a=10
    b=0
    print(a/b)
except ZeroDivisionError:
    print('handled')'''
'''try:
    a=13
    b=0
    print(a/b)
except ZeroDivisionError:
    print('handled')
    
except TypeError:
    print('i am inevitable')'''

'''try:
    a=int(input("enter a number: "))
    b=input("enter a value: ")
    print(a/b)
except ValueError:
    print('handled')'''

'''try:
    a=int(input("enter a number: "))
    b=input("enter a value: ")
    print(a/b)
except Exception:
    print('handled')'''

'''try:
    i=1
    while i<10:
        print(i)
        
except KeyboardInterrupt:
    print("jaya stops the error")'''

class TooYoungError(Exception):
    def __init__(self,msg):
        self.msg=msg
        
class TooOldError(Exception):
    def __init__(self,msg):
        self.msg=msg

age=int(input('enter your age: '))
if age<18:
    raise TooYoungError("you are too young to marry bro.... pls go to school")
elif age>65:
    raise TooOldError("You are expired old man....")
else:
    print("you will get a good girl soon")

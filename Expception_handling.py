#Zero division error

'''try:
    a=10
    b=0
    print(a/b)
except ZeroDivisionError:
    print("handled")'''

#type error 
'''try:
    a=int(input("Enter the 1st value:"))
    b=input("Enter the 2nd Value:")
    print(a+b)
except ZeroDivisionError:
    print("Handled")
except TypeError:
    print("Type Error Handled")'''

#Generic Error

'''try:
    i=1
    while i<10:
        print(i)
except exception:  #keybord error will only occur
    print("handled")'''


'''try:
    i=1
    while i<10:
        print(i)
except: #recover keyboard error
    print("handled")'''

#finally

'''try:
    i=1
    while i<10:
        print(i)
        i=i+1
except: #recover keyboard error
    print("handled")
finally:
    print("finally executed")'''

#custom exception

'''class YoungException(Exception):
    def __init__(self,msg):
        self.msg=msg
class OldException(Exception):
    def __init__(self,msg):
        self.msg=msg
age=int(input("enter the value"))
if age<18:
    raise YoungException('You are too Young to Marry')
elif age>=60:
    raise OldException('u are expired')
else:
    print('u will get match soon')'''

#assert

a='level'
assert a==a[::-1],'string is not palindrome'
print('palindrome')

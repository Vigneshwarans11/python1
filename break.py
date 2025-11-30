'''for i in range(1,10):
    print(i)
    break'''

'''for i in range(1,10,2):
    if i==2:
        break
    print(i)'''
        

'''for i in range(1,10):
    if(i==4 or i==5):
        break
    print(i)'''

'''for i in range(1,5,2):
    if i==1:
        print(i)
        break'''

'''for i in range(2,8):
    if i==3:
        print(i)
        break'''

'''#given num is prime or not

n=int(input("Enter the value:"))
for i in range(2,n):
    if n%i==0:
        print("it is not a prime")
        break      
else:
    print("prime")'''

'''#check list is homogeneous or heterogeneous
n= ['1',2,3,4,5.2,3.6,'a']
for i in n:
    if type(i)!=type(n[6]):
        print("heterogeneous")
        break
else:
    print("homogeneous")'''

'''username='Vignesh@33'
while True:
    a=input("enter ur username:")
    if username==a:
        print('login done')
        break'''




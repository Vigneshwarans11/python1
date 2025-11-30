#extract small letter
'''print([i for i in 'aSDFekL' if 'a'<=i<='z'])'''

#palindrome from list_datatype
'''a=['level','racecar','apple','hello']
print([i for i in a if i==i[::-1]])'''

#list
'''a=['vignesh','surya','vimal',30,50]
print([(i,len(i))if type(i) in (list,str,set,dict) else(i,1) for i in a])'''

#set
'''a=[1,2,3,4,5,6,7]
print([i**2 if i%2==0 else i**3 for i in a])'''

#dict
'''a=[1,2,3,4,5,6,7]
print({i :i**2 for i in a})'''

'''a={'a':1,'b':2,'c':3,'d':4,'e':'big'}
print({i:a[i] for i in a if type(a[i])==int})'''

'''a={'a':1,'b':2,'c':3,'d':4,'e':5}
print({i:a[i] for i in a if a[i]>1})'''

'''a=[1,2,3,4,5,6,7,8,9]
print({i:i**2 if i%2==0 else i**3 for i in a})'''









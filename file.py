'''a=open('sample.txt','w')
a.write('I am batman \nnaan than da leo\n')
data='good morning\n'
data1='good afternoon\n'
data2='good evening\n'
data3='good night\n'
a.writelines([data,data1,data2,data3])
#a.append('jaya... jayaaa.....')
a.close()
'''

'''a=open('sample.txt','w+')
a.write('I am batman \nnaan than da leo\n')
data='good morning\n'
data1='good afternoon\n'
data2='good evening\n'
data3='good night\n'
a.writelines([data,data1,data2,data3])
#a.append('jaya... jayaaa.....')
a.seek(0)
print(a.read())
a.close()'''

'''a=open('sample.txt','r')
print(a.read())
a.close()'''

'''a=open('sample.txt','r+')
print(a.read())
a.write('pal..... jaya...pal')
print(a.read())
a.close()'''

'''a=open('sample.txt','a+')
a.write('\nsdk than topuuu.....')
a.seek(0)
print(a.read())
a.close()'''

a=open('details.txt','w')
name='NAME: DINESH KUMAR S\n'
place='TIRUVANNAMALAI\n'
edu='B.E.ECE\n'
a.writelines([name,place,edu])
a.close()

b=open('details.txt','a+')
gender='GENDER: MALE\n'
ms='MARTIAL STATUS: SINGLE\n'
b.writelines([gender,ms])
b.seek(0)
print(b.read())
b.close()



#sql connection
'''import sqlite3
var=sqlite3.connect('ak.db')
var1=var.cursor()
#var1.execute("create table emp7(eid number,ename varchar,esal number)")
var1.execute("insert into emp7 values(13,'arun',23456)")
var1.execute("insert into emp7 values(15,'kumar',788787)")
var1.execute("insert into emp7 values(16,'nokesh',7887345)")
var1.execute("insert into emp7 values(17,'santhosh',78889027)")
res=var1.execute('select * from emp7')
print(res.fetchmany(2))
print(res.fetchall())
var.commit()
var.close()'''

'''import os
print(os.getcwd())'''

#task
'''import sqlite3
var=sqlite3.connect('ak1.db')
var1=var.cursor()
#var1.execute("create table std(sname varchar,sid number,sper number)")
var1.execute("insert into std values('arun',123,89)")
var1.execute("insert into std values('santhosh',124,72)")
var1.execute("insert into std values('nokesh',125,57)")
var1.execute("insert into std values('abi',126,74)")
var1.execute("insert into std values('kumar',128,89)")
var1.execute("insert into std values('santhosh',1244,72)")
var1.execute("insert into std values('nokesh',125,57)")
var1.execute("insert into std values('abi',126,74)")
var1.execute("insert into std values('arun',123,89)")
var1.execute("insert into std values('santhosh',124,72)")
var1.execute("insert into std values('nokesh',125,57)")
var1.execute("insert into std values('abi',126,74)")
var1.execute("insert into std values('arun',123,89)")
var1.execute("insert into std values('santhosh',124,72)")
var1.execute("insert into std values('nokesh',125,57)")
var1.execute("insert into std values('abi',126,74)")
res=var1.execute('select sname,sper from std')
print(res.fetchall())
var.commit()
var.close()'''


#file handling

'''a=open('ak.txt','w')
a.write('we want holiday\nwe want leave')
a.close()'''

#write
'''a=open('m1.txt','w')
data='good morning\n'
data1='good afternoon\n'
data2='good evening\n'
data3='good night'
a.writelines([data,data1,data2,data3])
a.close()'''


#write+read
'''a=open('m1.txt','w+')
data='good morning\n'
data1='good afternoon\n'
data2='good evening\n'
data3='good night'
a.writelines([data,data1,data2,data3])
a.seek(0)
var=a.read()
print(var)
a.close()'''


#read
'''a=open('m1.txt','r')
#data='good morning\n'
#data1='good afternoon\n'
#data2='good evening\n'
#data3='good night'
#a.writelines([data,data1,data2,data3])
#a.seek(0)


var=a.read()
print(var)
a.close()'''

#read and write
'''a=open('m1.txt','r+')
data='good morning\n'
data1='good afternoon\n'
data2='good evening\n'
data3='good night'
a.writelines([data,data1,data2,data3])
a.seek(0)

var=a.read()
print(var)
a.close()'''


#append
a=open('m1.txt','a')
'''data='good morning\n'
data1='good afternoon\n'
data2='good evening\n'
data3='good night'
a.writelines([data,data1,data2,data3])'''
a.write('sweetdreams')
a.close()

#append and read
'''a=open('m1.txt','a')
#data='good morning\n'
#data1='good afternoon\n'
#data2='good evening\n'
#data3='good night'
#a.writelines([data,data1,data2,data3])
a.write('sweetdreams')
a=open('m1.txt','r')
var=a.read()
print(var)
a.close()'''


#write and append
a=open('m2.txt','w')
name='vignesh\n'
age='21\n'
place='pdkt\n'
a.writelines([name,age,place])
a=open('m2.txt','a')
a.write('Male\n')
a.write('Single')
a=open('m2.txt','a')
a.close()












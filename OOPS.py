 '''class sdk:
    a=7
    b=38
ob1=sdk()
print(type(ob1))
ob1.a=8
ob1.b=39
print(ob1.a,ob1.b,sdk.a,sdk.b)
sdk.a,sdk.b=8,39
print(sdk.a,sdk.b,ob1.a,ob1.b)'''

'''class company:
    cname="SDK Industries"
    cloc="Tiruvannamalai"
    cceo="SDK"
emp1=company()
emp2=company()
emp3=company()
emp1.name="jaya"
emp1.id=15
emp2.name="arun"
emp2.id=3
emp3.name="santhosh"
emp3.id=43
print(company.cloc)
print(emp1.cname)
print(emp1.cname,emp1.cloc,emp1.cceo,emp1.name,emp1.id)'''

'''class lib:
    lname="jaya library"
    loc="thirukovilur"
    lid=15
    def __init__(self,vname,vid,vage):
        self.vname=vname
        self.vid=vid
        self.vage=vage
    def display(self):
        print(self.vname,self.vid,self.vage,self.lname,self.loc,self.lid)
    def modify_ob(self,new_name,new_id,new_age):
        self.vname=new_name
        self.vid=new_id
        self.vage=new_age

ob1=lib("sdk",77,22)
ob2=lib("santhosh",42,21)
ob3=lib("arun",3,21)
ob3.display()
ob3.modify_ob("yussouf",60,21)
ob3.display()
print("calling object method using class name")
lib.display(ob2)'''

'''class bank:
    b_name='Indian Overseas Bank'
    b_br_no='IOB106'
    b_loc='Tiruvannamalai'
    def __init__(self,cname,cacc,cbal,cloc):
        self.cname=cname
        self.cacc=cacc
        self.cbal=cbal
        self.cloc=cloc

    def display(self):
        print(self.cname,self.cacc,self.cbal,self.cloc,self.b_name,self.b_br_no,self.b_loc)

    def modify_ob(self,new_cname,new_cacc,new_cbal,new_cloc):
        self.cname=new_cname
        self.cacc=new_cacc
        self.cbal=new_cbal
        self.cloc=new_cloc

ob1=bank("deepak",109,35000,"Arani")
ob2=bank("jaya",115,25000,"tirukovilur")
ob3=bank("arun",103,30000,"Arunai")
ob1.display()
ob2.display()
bank.modify_ob(ob1,"deepak",119,35500,"Arani")
bank.display(ob1)'''



'''class shop:
    b_name='Ganesh hardwares'
    b_br_no='tvm101'
    b_loc='Tiruvannamalai'

    def __init__(self,cname,cph,cloc):
        self.cname=cname
        self.cph=cph
        self.cloc=cloc

    def display(self):
        print(self.cname,self.cph,self.cloc,self.b_name,self.b_br_no,self.b_loc)

    def modify_ob(self,new_cname,new_cph,new_cloc):
        self.cname=new_cname
        self.cph=new_cph
        self.cloc=new_cloc
    @classmethod
    def display_cls(cls):
        print(cls.b_name,cls.b_br_no,cls.b_loc)

    @classmethod
    def modi(self,new_bname):
        self.b_name=new_bname

    @classmethod
    def modify_cls(cls,new_b_name,new_b_br_no,new_b_loc):
        cls.b_name=new_b_name
        cls.b_br_no=new_b_br_no
        cls.b_loc=new_b_loc
        

ob1=shop("deepak",9334492345,"Arani")
ob2=shop("jaya",6379952094,"tirukovilur")
ob3=shop("arun",8122512801,"Arunai")
ob1.display_cls()



ob1.b_name="trends"
ob1.display()
ob2.display()
ob3.display()
ob1.display()
ob2.display()
ob3.display()
shop.modify_ob(ob1,"deepak",9334492000,"Arani")
shop.display(ob1)
shop.display_cls()
ob1.modify_cls('Ganesh hardwares','tvm200','Tiruvannamalai')
ob1.display()
ob2.display()
ob3.display()'''


'''class bank:
    b_name='Indian Overseas Bank'
    b_br_no='IOB106'
    b_loc='Tiruvannamalai'
    def __init__(self,cname,cacc,cbal,cloc):
        self.cname=cname
        self.cacc=cacc
        self.cbal=cbal
        self.cloc=cloc

    def display(self):
        print(self.cname,self.cacc,self.cbal,self.cloc,self.b_name,self.b_br_no,self.b_loc)

    def modify_ob(self,new_cname,new_cacc,new_cbal,new_cloc):
        self.cname=new_cname
        self.cacc=new_cacc
        self.cbal=new_cbal
        self.cloc=new_cloc
        
    def deposit(self,amount):
        self.cbal=self.add(self.cbal,amount)
        
    @staticmethod
    def add(a,b):
        return a+b
    
    def withdraw(self,amount):
        self.cbal=self.sub(self.cbal,amount)
    @staticmethod
    def sub(a,b):
        return a-b

ob1=bank("deepak",109,35000,"Arani")
ob2=bank("jaya",115,25000,"tirukovilur")
ob3=bank("arun",103,30000,"Arunai")
ob1.display()
ob2.display()
bank.modify_ob(ob1,"deepak",119,35500,"Arani")
bank.display(ob1)

ob1.deposit(2000)
ob1.display()'''

'''class app:
    apn='whatsapp'
    appv=2.1
    def __init__ (self,add_dp):
        self.add_dp=add_dp
    def display(self):
        print(self.add_dp)
        
class whatsapp_1(app):
    def __init__ (self,add_dp,add_story):
        super().__init__(add_dp)
        self.add_story=add_story
    def display_1(self):
        super().display()
        print(self.add_story)
        
obj1=whatsapp_1('sdk_dp','jaya_story')
obj1.display_1()'''

'''class app:
    apn='whatsapp'
    def __init__ (self,version,add_dp):
        self.version=version
        self.add_dp=add_dp
    def display(self):
        print(self.version,self.add_dp)
        
class whatsapp_1(app):
    def __init__ (self,version,add_dp,add_story):
        super().__init__(version,add_dp)
        self.add_story=add_story
    def display_1(self):
        super().display()
        print(self.add_story)

class meta_whatsapp(whatsapp_1):
    def __init__ (self,version,add_dp,add_story,payment):
        super().__init__(version,add_dp,add_story)
        self.payment=payment
    def display_2(self):
        super().display_1()
        print(self.payment)
    
        
obj1=meta_whatsapp(2.7,'sdk_dp','jaya_story',7000)
obj1.display_2()'''

'''class basic_details:
    def __init__(self,name,roll,dob):
        self.name=name
        self.roll=roll
        self.dob=dob
    def display(self):
        return self.name,self.roll,self.dob
class edu(basic_details):
    def __init__(self,name,roll,dob,deg,stream,cgpa):
        super().__init__(name,roll,dob)
        self.deg=deg
        self.stream=stream
        self.cgpa=cgpa
    def display_1(self):
        print(super().display(),f"degree : {self.deg}",f"Stream : {self.stream}",f"CGPA : {self.cgpa}",sep='\n')
class resume(edu):
    def display_2(self):
        super().display_1()
        
ob=resume('sdk',7,'13/10/02','be','ece',8.9)
ob.display_2()'''

'''class basic:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f"Name : {self.name}",f"Age : {self.age}",sep='\n')

        
class edu:
    def __init__(self,degree,per):
        self.degree=degree
        self.per=per
        
    def display_1(self):
        print(f"Degree : {self.degree}",f"Percentage : {self.per}%",sep='\n')
        
class  resume(basic,edu):
    def __init__(self,name,age,degree,per,sal):
        basic.__init__(self,name,age)
        edu.__init__(self,degree,per)
        self.sal=sal
    def display_2(self):
        basic.display(self)
        edu.display_1(self)
        print(f"Salary : {self.sal}")
        
ob1=resume(input("enter name: "),int(input("enter age :")),"B.E",89.1,18000)
ob1.display_2()'''

'''class chat:
    contacts={'jaya':[],'mani':[],'yussouf':[]}
    def send(self):
        name=input("Enter a name : ")
        if name in self.contacts:
            message=input("Enter your messagae : ")
            self.contacts[name].append(message)
        else:
            print("name does not exist in contact")

    def add(self):
        new_name=input("Enter new contact: ")
        if new_name not in self.contacts:
            self.contacts[new_name]=[]
            print("contact added successfully")
        else:
            print("contact already exist")
    def display(self):
        print(self.contacts)
        
class whatsapp(chat):
    pass
class facebook(chat):
    pass
obj1=whatsapp()
obj1.add()
obj1.display()'''

class basic:
    def __init__(self,name,phone,accno):
        self.name=name
        self.phone=phone
        self.accno=accno
        
    def display(self):
        print(self.name,self.phone,self.accno,sep='\n')
        
class bank:
    def __init__(self,b_name,acctyp,bal):
        self.b_name=b_name
        self.acctyp=acctyp
        self.bal=bal

    def display_1(self):
        print(self.b_name,self.acctyp,self.bal,sep='\n')

        
class atmcard:
    def __init__(self,name,phone,accno,b_name,acctyp,bal,crdtyp):
        basic.__init__(self,name,phone,accno)
        bank.__init__(self,b_name,acctyp,bal)
        self.crdtyp=crdtyp

    def display_2(self):
        basic.display(self)
        bank.display_1(self)
        print(self.crdtyp)
        
obj1=atmcard("Dinesh Kumar",9500363784,5104211,"IOB","savings acc",5000,"platinum card")
obj1.display_2()

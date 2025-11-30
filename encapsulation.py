
##protecter
'''class bank:
    _b_name='abs'
    _b_loc='gh8'
    def __init__(self,cname,cid):
        self.cname=cname
        self.cid=cid
    def display(self):
        print(self.cname,self.cid)
obj1=bank('abc',34)
obj1.display()
print(obj1._b_name,obj1._b_loc)'''

##private member

'''class bank:
    _b_name='abs'
    _b_loc='gh8'
    __b_code= 123894
    def __init__(self,cname,cid):
        self.cname=cname
        self.__cid=cid
    def display(self):
        print(self.cname,self.__cid)
obj1=bank('abc',34)
obj1.display()
print(obj1._b_name,obj1._b_loc,obj1.__b_code)'''







'''
class bank:
    bname='HDFC'
    bloc='chennai'
    __bifsc=4848514
    def __init__(self,cname,cid,cpin):
        self.cname=cname
        self.cid=cid
        self.cpin=cpin
    def __display(self):
        print(self.cname,self.cid,self.cpin)
obj1=bank('bgsyhgg',1454,124584)
obj1._bank__display()
print(bank.bname,bank.bloc)
print(bank._bank__ifsc)'''



'''class clg:
    cname='rit'
    cloc='chennai'
    def __init__(self,sname,sage,spercent):
        self.sname=sname
        self.sage=sage
        self.spercent=spercent
    def __display(self):
        print(self.sname,self.sage,self.spercent)
obj1=clg('vignesh',18,'90%')
obj1._clg__display()'''


#using within class
'''
class bank:
    bname='HDFC'
    bloc='chennai'
    __bifsc=4848514
    def __init__(self,cname,cid,cpin):
        self.cname=cname
        self.cid=cid
        self.__cpin=cpin
    def __display(self):
        print(self.cname,self.cid,self.__cpin)
    #getters
    def get_cpin(self):
        print(self.__cpin)
obj1=bank('bgsyhgg',1454,124584)
obj1.get_cpin()'''

##modify value using get to set method
'''
class bank:
    bname='HDFC'
    bloc='chennai'
    __bifsc=4848514
    def __init__(self,cname,cid,cpin):
        self.cname=cname
        self.cid=cid
        self.__cpin=cpin
    def __display(self):
        print(self.cname,self.cid,self.__cpin)
    #getters
    def get_cpin(self):
        print(self.__cpin)
    def set_cpin(self,new_pin):
        self.__cpin=new_pin
obj1=bank('bgsyhgg',1454,124584)
obj1.get_cpin()
obj1.set_cpin(4585)
obj1.get_cpin()'''


class clg:
    cname='rit'
    cloc='chennai'
    __cid=3422
    def __init__(self,sname,sage,spercent):
        self.sname=sname
        self.sage=sage
        self.__spercent=spercent
    def __display(self):
        print(self.sname,self.sage,self.__spercent)
    #getters
    def get_spercent(self):
        print(self.__spercent)
    def set_spercent(self,new_spercent):
        self.__spercent=new_spercent
obj1=clg('vignesh',18,'90%')
##obj1.get_spercent()
obj1.set_spercent('98%')
obj1.get_spercent()








        
        
        

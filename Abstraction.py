from abc import ABC,abstractmethod
'''class send(ABC):
    @abstractmethod
    def msg(self):
        pass
    @abstractmethod
    def msg1(self):
        pass

class send1(send):
    def msg(self):
        print("Hi Jaya")

    def msg1(self):
        print("Do you love orange")
        
obj=send1()
obj.msg()
obj.msg1()'''

class atm(ABC):
    @abstractmethod
    def check_balance(self):
        pass
    @abstractmethod
    def deposit(self):
        pass
    @abstractmethod
    def withdraw(self):
        pass

    
class atm1(atm):
    Amount=0
    password='2002'
    def check_balance(cls):
        verfi=input("Enter password for checking :")
        if cls.password==verfi:
            print('The balance Amount',cls.Amount)
        else:
            print("incorrect password ")
    def deposit(cls):
        verfi=input("Enter password for deposit:")
        if cls.password==verfi:
            dep=int(input("Deposit Amount: "))
            cls.Amount=cls.Amount+dep
        else:
            print("incorrect password")
            
    def withdraw(cls):
        verfi=input("Enter password for withdrawl:")
        if cls.password==verfi:
            wit=int(input("Withdraw Amount: "))
            cls.Amount=cls.Amount-wit
        else:
            print("incorrect password")

            
sdk=atm1()
sdk.deposit()
sdk.check_balance()
sdk.withdraw()
sdk.check_balance()

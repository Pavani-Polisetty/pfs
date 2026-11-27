'''
class Phone():
    ringtone="hello hello"  #class attribute
    
    def Wallpaper(self):#methods
        print("python")

lasya=Phone()  #object creation
print(lasya.ringtone) #accessing class attributes through object


lasya.ringtone = "Chaloo Chaloo"

print(f"lasya --ringtone{lasya.ringtone}")
print(lasya.Wallpaper())

sravya=Phone()
print(sravya.ringtone)



class Codegnan():
    institute = "codegnan"

    def Student_info(self,name,marks,college,passout):
        self.name = name
        self.marks = marks
        self.college = college
        self.passout = passout
        print(self.institute,name,marks,college,passout)
    def Display(self):
        print(self.name)

pavani = Codegnan()
eekshi = Codegnan()


pavani.Student_info("Pavani",900,"Techgnan",2025)
eekshi.Student_info("Eekshitha",999,"Techgnan",2027)
pavani.Display()
eekshi.Display()
 


#initialize constructor
class Code():
    institute = "CODEGNAN"

    def __init__(self,name,age,marks):  #dunder methods
        self.name = name
        self.age = age
        self.marks = marks

    def Display(self):
        print(self.name,self.age,self.marks)


obj = Code("Pavani",45,900)

obj.Display()





class Bank():
    Bank_name="codegnan"

    def __init__(self,acc_no,pin_no,check_balance):
        self.account = acc_no
        self.pin=pin_no
        self.balance=check_balance


    def Display(self):
        print(self.account,self.balance)
        
        
    def Deposit(self, amount):
        if amount % 100 == 0:

            for i in range(3):
                c_pin = int(input("Enter PIN: "))

                if self.pin == c_pin:
                    self.balance += amount
                    print("Successfully credited")
                    print("Available Balance:", self.balance)
                    return

                else:
                    print("Wrong PIN entered")
                    print("Attempts left:", 2-i)

            print("Transaction failed. 3 wrong attempts.")

        else:
            print("Accepted only 100, 200, 500")


acc_no = int(input())
pin_no = int(input())
check_balance = int(input())
       
obj=Bank(acc_no,pin_no,check_balance)

while True:
    print("1.Display\n2.Deposit\n3.Withdraw")
    n=int(input())
    if n==1:
        obj.Display()
    elif n==2:
        amount=int(input())
        if amount>0:
            obj.Deposit(amount)
    elif n==3:
        pass
    elif n==4:
        break


class Bank:
    Bank_name = "Codegnan"

    def __init__(self):
        self.accounts = {}

    def Create_account(self):
        acc_no = int(input("Enter account number: "))

        if acc_no in self.accounts:
            print("Account already exists")
            return

        pin = int(input("Create PIN: "))
        amount = int(input("Enter initial balance: "))

        self.accounts[acc_no] = {
            "pin": pin,
            "balance": amount
        }

        print("Account created successfully")

    def Login(self):
        acc_no = int(input("Enter account number: "))

        if acc_no not in self.accounts:
            print("Account not found")
            return

        for i in range(3):
            pin = int(input("Enter PIN: "))

            if self.accounts[acc_no]["pin"] == pin:
                print("Login successful")
                self.Menu(acc_no)
                return
            else:
                print("Wrong PIN")
                print("Attempts left:", 2-i)

        print("Account login failed")

    def Deposit(self, acc_no):
        amount = int(input("Enter deposit amount: "))

        if amount > 0 and amount % 100 == 0:
            self.accounts[acc_no]["balance"] += amount
            print("Successfully credited")
            print("Balance:", self.accounts[acc_no]["balance"])
        else:
            print("Enter amount in multiples of 100")

    def Withdraw(self, acc_no):
        amount = int(input("Enter withdrawal amount: "))

        if amount > 0 and amount % 100 == 0:
            if amount <= self.accounts[acc_no]["balance"]:
                self.accounts[acc_no]["balance"] -= amount
                print("Successfully debited")
                print("Balance:", self.accounts[acc_no]["balance"])
            else:
                print("Insufficient balance")
        else:
            print("Enter amount in multiples of 100")

    def Change_pin(self, acc_no):
        old_pin = int(input("Enter old PIN: "))

        if old_pin == self.accounts[acc_no]["pin"]:
            new_pin = int(input("Enter new PIN: "))
            self.accounts[acc_no]["pin"] = new_pin
            print("PIN changed successfully")
        else:
            print("Wrong PIN")

    def Menu(self, acc_no):
        while True:
            print("\n1. Deposit")
            print("2. Withdraw")
            print("3. Change PIN")
            print("4. Logout")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                self.Deposit(acc_no)

            elif choice == 2:
                self.Withdraw(acc_no)

            elif choice == 3:
                self.Change_pin(acc_no)

            elif choice == 4:
                print("Logged out successfully")
                break

            else:
                print("Invalid choice")


obj = Bank()

while True:
    print("\n1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        obj.Create_account()

    elif choice == 2:
        obj.Login()

    elif choice == 3:
        print("Thank you for using our bank")
        break

    else:
        print("Invalid choice")




class Bank:
    Bank_name="codegnan"
    accounts={}
    
    def Create_Act(self,act_no,pin,Balance):
        self.act_no=act_no
        self.pin=pin
        self.Balance=Balance
        
        self.accounts[self.act_no]=[self.pin,self.Balance]
        print("account created succefully")
    
    def Login(self,login_act_no,login_pin):
        if login_act_no in self.accounts:
            
            if self.accounts[login_act_no][0]==login_pin:
                print("succesfully login")
            else:
                print("invalid pin")
        
            
            
    def Deposit(self, act_no, pin, amount):
        if act_no in self.accounts:
            if self.accounts[act_no][0] == pin:
                if amount > 0 and amount % 100 == 0:
                    self.accounts[act_no][1] += amount
                    print("Amount credited successfully")
                    print("Available balance:", self.accounts[act_no][1])
                else:
                    print("Enter amount in multiples of 100")
            else:
                print("Entered wrong PIN")
        else:
            print("Account not found")
            
            
    def Withdraw(self,act_no,pin,amount):
        if act_no in self.accounts:
            if self.accounts[act_no][0]==pin:
                if amount > 0 and amount % 100 == 0:
                    self.accounts[act_no][1]-=amount
                    print("amount debited succefully")
                else:
                    print("Enter amount in multiples of 100")
            else:
                print("entered wrong pin")
        else:
            print("Account not found")
            
    def Change_pin(self):
        self.pin=int(input())
        self.new_pin=int(input())
        if self.accounts[act_no][0]==pin:
            self.accounts[act_no][0]=self.new_pin
            print("pin changed succefully")
        else:
            print("enter pin was wrong")
              
    
act=Bank()
while True:
    print("1.Login\n2.Register\n3.Exit\n4.View")
    choice=int(input("Choose option :"))
    
    if choice==1:
        login_act_no=int(input("enter account number"))
        if login_act_no in act.accounts:
            login_pin=int(input("enter login pin"))
            act.Login(login_act_no,login_pin)
            while True:
                choose=int(input("enter your choice:\n1.Deposit\n2.Withdraw\n3.Change_pin\n4.View\n5.Logout:"))
                if choose==1:
                    pin=int(input("enter pin:"))
                    amount=int(input("enter amount:"))
                    act.Deposit(login_act_no, pin, amount)
                    
                    
                elif choose==2:
                    pin=int(input("enter pin:"))
                    amount=int(input("enter amount:"))
                    act.Withdraw(login_act_no,pin,amount)
                    
                elif choose==3:
                    act.Change_pin()
                    
                    
                    
                elif choose==4:
                    print(act.accounts[act_no])
                    
                elif choose==5:
                    break
                
        else:
            print("account not exist")
        
    
    elif choice==2:
        
        act_no=int(input("Create four digits act_no:"))
        pin=int(input("enter pin:"))
        Balance=int(input("enter balance:"))
        act.Create_Act(act_no,pin,Balance)
        
        
        
    elif choice==3:
        break
    
    elif choice==4:
        print(act.accounts)





#encapsulation
class Bank():
    def __init__(self,name,pin,balance):
        self.name=name      		#public can be changed any where
        self._pin=pin			#protected can be changes within the class
        self.__balance=balance    	#private cannot be changed 
        
    def Display(self):
        print(self.name,self._pin,self.__balance)
    
ac1=Bank("john",1234,1000)
print(ac1.name)
ac1.name="ram"
ac1.Display()

print()
ac1._pin=9999
ac1.Display()


ac1.__balance=0
ac1.Display()

ac1._Bank__balance=0   #mangling to access private attribute make the class into protected and then access the private attribute
ac1.Display()




#Single Inheritance
class Base():
    name1 = "This is base class"

class Child(Base):
    name = "This is child class"


obj=Child()
print(obj.name)


print(obj.name1)


b=Base()
print(b.name1)
##print(b.name) can not be accessed 



#Multiple Inheritance

class Father():
    def F1(self):
        print("This is father class")

class Mother():
    def M1(self):
        print("This is mother class")

class Child(Mother,Father):
    def C1(self):
        print("This is child class")



obj=Child()
obj.C1()
obj.M1()
obj.F1()



#multilevel Inheritance
class GrandFather():
    def G1(self):
        print("This is grandfather class")

class Father(GrandFather):
    def F1(self):
        print("This is Father  class")


class Child(GrandFather):
    def C1(self):
        print("This is Child class")

obj=Father()
obj.F1()
obj.G1()




class Father():
    def F1(self):
        print("This is father class")

class Brother(Father):
    def B1(self):
        print("This is brother class")

class Sister(Father):
    def S1(self):
        print("This is sister class")


obj=Sister()
obj.S1()
obj.F1()

obj1=Brother()
obj1.B1()
obj1.F1()





#with super key word
class Codegnan:
    def __init__(self,name,email,phone):
        self.name=name
        self.email=email
        self.phone=phone
        
    def Display(self):
        print(self.name,self.email,self.phone)


class Students(Codegnan):
    def __init__(self,name,email,phone,graduation,course):
        super().__init__(name,email,phone)
        self.graduation=graduation
        self.course=course
        
    def Display(self):
        super().Display()
        print(self.graduation,self.course)
        


  
class Trainers(Students):
    def __init__(self,name,email,phone,graduation,course,subject):
        super().__init__(name,email,phone,graduation,course)
        self.subject=subject
        
    def Display(self):
        super().Display()
        print(self.subject)

        
       
       
       
t=Trainers("john","john@gmail.com",2345,"btech","pfs","python")
t.Display()


s=Students("john","john@gmail.com",123456,"btech","pfs")
s.Display()


class Developer(Codegnan):
    def __init__(self,name,email,phone,salary,bank_acc):
        super().__init__(name,email,phone)
        self.salary=salary
        self.bank_acc=bank_acc
        
    def Display(self):
        super().Display()
        print(self.salary,self.bank_acc)


d=Developer("Pavani","pavani@gmail.com",123456,20000,45374647)
d.Display()


#polymorphism

class Father():
    def F1(self):
        print("this is father class")
        
        
class Mother():
    def F1(self):
        print("this is mother class")
        
class Child(Mother,Father):
    def C1(self):
        print("this is child class")
        
        
obj=Child()
obj.Z1()
print(Child.mro())   #methods resoultion order


#method overloading
class Hotel:
    def Items(self,*items):
        print(items)
    
        
        
order1=Hotel()
order1.Items("chicken","mutton","biryani")

order1.Items("chicken")


class Hotel:
    def Items(self,**items):
        print(items)
    
        
        
order1=Hotel()
#order1.Items("chicken"=1,"mutton","biryani")

order1.Items(chicken=5,mutthon=3)



#duck typing
class Phpay():
    def Pay(self):
        print("phonpay")
        
        
class Gpay():
    def Pay(self):
        print("google pay")
        
        
        
def Payment(obj):
    obj.Pay()


Payment(Phpay())   #duck typing



#Student managemanet system

import random as r
class Student_Management_System():
    student_data={}
    def Create(self,year,section,class_name,name,age,marks):
        self.year = year
        self.section=section
        self.class_name=class_name
        self.roll = r.randint(1, 999)
        student_id = f"{year}{section}{class_name}{self.roll:03d}"
        self.student_data[student_id] = {
            "Name": name,
            "Age": age,
            "Marks": marks
        }
        print("Student ID:", student_id)



obj=Student_Management_System()
while True:
    n=int(input("1.Create account in student portal:\n2.view the created account:\n3.View all accounts"))
    if n==1:
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        marks = float(input("Enter marks: "))
        
        year=int(input("Enter year of joining:"))
        section=input("Enter your section:")
        class_name=int(input("Enter your class:"))
        
        obj.Create(year, section, class_name,name,age,marks)
    elif n==2:
        id = input("Enter Student ID: ")

        if id in obj.student_data:
            print("Student Details:")
            print(obj.student_data[id])
        else:
            print("Student ID not found")

    elif n==3:
        print(obj.student_data)




#operator overloading
class Bank():
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance        
        
    def __sub__(self,other):
        print("substraction:")
        return self.balance-other.balance

    def __lt__(self,pardhu):
        print("lessthan")
        return self.balance<pardhu.balance
    
    def __gt__(self,onr6):
        print("greater than;")
        print(self.balance>onr6.balance)
        
    
ac1=Bank("john",500)
ac2=Bank("ram",900)

print(ac1>ac2)


#abstarct-Internal function hides
from abc import ABC,abstractmethod

class Car(ABC):
    @abstractmethod
    def Drive(self):
        print("i am driving witha steering:")
        
    @abstractmethod
    def Back(self):
        print("moving back")
    
class Bike(Car):
    def Drive(self):
        print("i am driving with handle")
        
    def Back(self):
        print("jsldjfjl")
        
    
        
b=Bike()
b.Back()



from abc import ABC,abstractmethod
class Contact_management(ABC):
    @abstractmethod
    def Add_contact(self,name,phone_no):
        pass
    @abstractmethod
    def View(self):
        pass
    @abstractmethod
    def Change_name(self,old_name,new_name):
        pass

class Contact_management_system(Contact_management):
    contact={}
    def Add_contact(self, name, phone_no):

        with open("contacts.csv", "r") as file:
            info = file.readlines()

        for i in info[1:]:
            data = i.strip().split(",")

            if data[0] == name or data[1] == str(phone_no):
                print("Contact already exists")
                return False

        with open("contacts.csv", "a") as file:
            file.write(f"{name},{phone_no}\n")

        print("Contact added successfully")
        return True
            
    def View(self):
        with open("contacts.csv","r") as file:
            return file.readlines()
    def Change_name(self, old_name, new_name):

        with open("contacts.csv", "r") as file:
            info = file.readlines()

        found = False

        for i in range(1, len(info)):
            data = info[i].strip().split(",")

            if data[0] == old_name:
                data[0] = new_name
                info[i] = ",".join(data) + "\n"
                found = True

        if found:
            with open("contacts.csv", "w") as file:
                file.writelines(info)

            print("Name changed successfully")

        else:
            print("Contact not found")



          
obj=Contact_management_system()
     
while True:
    n=int(input("1.Creat contact\n2.View contacts\n3.Exists"))
    if n==1:
        name=input()
        phone_no=int(input())
        obj.Add_contact(name,phone_no)
    elif n==2:
        print(obj.View())
    elif n == 3:
        old_name = input("Enter old name: ")
        new_name = input("Enter new name: ")

        obj.Change_name(old_name, new_name)



'''



 




















































































        



#exception hadling
'''
a=10
try:
    print(a)
    print(a/2)
    
    l=[1,2,3]
    print(l[0])
    
    d={1:"a",2:"b"}
    print(d[2])
    
    x="n"
    print(x+"x")
    
    n=list(map(int,input().split()))
    print(n5)
    

except NameError:
    print("variable not exists")
    
except ZeroDivisionError:
    print("you cannot divisible by 0")
    
except IndexError:
    print("values should be in range")
    
except KeyError:
    print("try to use existing info")
    
except TypeError:
    print("you cannot add differernce datatypes")
    

except ValueError:
    print("please check the data type")
    
else:
    print("done")
    
finally:
    print("completed")


#exept-in this it will print our own error
import os
def create_file(file):
    try:
        os.mkdir(file)
    
    except FileExistsError:
        print("file already exists")
    else:
        print("file created succesfullly")
    
    
def Path():
    print(os.getcwd())
    
    
def Delet(file):
    try:
        os.rmdir(file)
        
    finally:
        print("completed")
 
while True:
    n=int(input("1.Createfile\n2.path\n3.Delete file:"))
    if n==1:
        file=input()
        create_file(file)
    elif n==2:
        Path()
    elif n==3:
        file=input("enter remove file name:")
        Delet(file)


#exception-in this internally they have written for the particular error that will print
a=10
try:
    print(a)
    print(a/2)
    
    l=[1,2,3]
    print(l[0])
    
    d={1:"a",2:"b"}
    print(d[2])
    
    x="n"
    print(x+10)

 
except Exception as error:
    print(error)


#file handling
file=open("transact.txt","w")

file.write("Previous content is override")

print("success")
file.close()

file=open("transact.txt","r")

print(file.read())
print("success")
file.close()


file=open("transact.txt","a")

print(file.read())

print(file.readline())#reads line by line and print line by line

print(file.readlines())#reads all lines and display in list format




file=open("pavani.txt",mode='a')
file.write("\ni am good how are you")

print("success")
file.close()



with open("babu.txt","w+") as file:
    file.write("try to develop a real world application")
    print("success")
    print(file.tell())
    file.seek(0)
    print(file.read())


with open("babu.txt","r+") as file:
    file.write("hello how are you")
    print("success")
    print(file.tell())
    file.seek(0)
    print(file.read())


#adding data to csv file
with open("transaction.csv","a") as file:
    file.write("pavani,23,1000\n")
    print("success")

'''

f = open("Pavani.txt", "w")

f.write(f"{'python programing':<40}")
f.write(f"{'easy programming langugae':<40}")
f.write("good to learn")

f.close()























    
















    

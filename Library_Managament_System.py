
import random


# ================= PERSON CLASS =================

class Person:

    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email


# ================= LIBRARIAN CLASS =================

class Librarian(Person):

    librarians = {}

    def __init__(self, name, phone, email, username, password):
        super().__init__(name, phone, email)

        self.username = username
        self.__password = password

    # Librarian Registration
    def Register(self):

        print("\n====== LIBRARIAN REGISTRATION ======")

        name = input("Enter Name: ")
        phone = input("Enter Phone: ")
        email = input("Enter Email: ")
        username = input("Create Username: ")

        if username in self.librarians:
            print("Username Already Exists!")
            return

        password = input("Create Password: ")

        librarian = Librarian(
            name, phone, email, username, password
        )

        self.librarians[username] = librarian

        print("\nLibrarian Registered Successfully!")

    # Librarian Login
    def Login(self):

        print("\n====== LIBRARIAN LOGIN ======")

        username = input("Enter Username: ")
        password = input("Enter Password: ")

        librarian = self.librarians.get(username)

        if librarian and librarian.__password == password:

            print("\nLibrarian Login Successful!")
            print("Welcome", librarian.name)

            return librarian

        print("Invalid Username or Password")
        return None


# ================= STUDENT CLASS =================

class Student(Person):

    students = {}

    def __init__(self, student_id, name, phone, email, password):
        super().__init__(name, phone, email)

        self.student_id = student_id
        self.__password = password
        self.borrowed_books = []

    # Student Registration
    def Register(self):

        print("\n====== STUDENT REGISTRATION ======")

        name = input("Enter Name: ")
        phone = input("Enter Phone: ")
        email = input("Enter Email: ")
        password = input("Create Password: ")

        student_id = "STU" + str(random.randint(1000, 9999))

        while student_id in self.students:
            student_id = "STU" + str(random.randint(1000, 9999))


        student = Student(
            student_id, name, phone, email, password
        )

        self.students[student_id] = student

        print("\nStudent Registration Successful!")
        print("Your Student ID:", student_id)

    # Student Login
    def Login(self):

        print("\n====== STUDENT LOGIN ======")

        student_id = input("Enter Student ID: ")
        password = input("Enter Password: ")

        student = self.students.get(student_id)

        if student and student.__password == password:

            print("\nStudent Login Successful!")
            print("Welcome", student.name)

            return student

        print("Invalid Student ID or Password")
        return None

    # Student Details
    def Display(self):

        print("\n----- STUDENT DETAILS -----")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Email:", self.email)


# ================= BOOK CLASS =================

class Book:

    def __init__(self, book_id, title, author, quantity):

        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity

    def Display(self):

        print("Book ID:", self.book_id)
        print("Book Name:", self.title)
        print("Author:", self.author)
        print("Quantity:", self.quantity)


# ================= LIBRARY CLASS =================

class Library:

    def __init__(self):

        self.books = {

            101: Book(101, "Python", "Guido", 5),
            102: Book(102, "Java", "James Gosling", 3),
            103: Book(103, "SQL", "Codd", 4),
            104: Book(104, "HTML", "Tim Berners-Lee", 2),
            105: Book(105, "Data Science", "John", 3)

        }

    # Display Available Books
    def Display_Books(self):

        print("\n====== AVAILABLE BOOKS ======")

        for book in self.books.values():

            if book.quantity > 0:
                book.Display()
                print("----------------------")

    # Search Books
    def Search_Book(self):

        search = input("Enter Book ID or Book Name: ")

        found = False

        for book in self.books.values():

            if (search.lower() == str(book.book_id)
                    or search.lower() in book.title.lower()):

                book.Display()
                found = True

        if not found:
            print("Book Not Found")

    # Allocate Books
    def Allocate_Book(self, student):

        try:
            book_id = int(input("Enter Book ID: "))

        except ValueError:
            print("Enter Valid Book ID")
            return

        if book_id not in self.books:
            print("Invalid Book ID")
            return

        book = self.books[book_id]

        if book.quantity <= 0:
            print("Book Not Available")
            return

        if book_id in student.borrowed_books:
            print("You Already Borrowed This Book")
            return

        book.quantity -= 1
        student.borrowed_books.append(book_id)

        print("Book Allocated Successfully!")

    # Return Books
    def Return_Book(self, student):

        if not student.borrowed_books:
            print("No Borrowed Books")
            return

        self.View_Borrowed_Books(student)

        try:
            book_id = int(input("Enter Book ID to Return: "))

        except ValueError:
            print("Enter Valid Book ID")
            return

        if book_id in student.borrowed_books:

            student.borrowed_books.remove(book_id)
            self.books[book_id].quantity += 1

            print("Book Returned Successfully!")

        else:
            print("You Have Not Borrowed This Book")

    # View Borrowed Books
    def View_Borrowed_Books(self, student):

        print("\n====== BORROWED BOOKS ======")

        if not student.borrowed_books:
            print("No Books Borrowed")
            return

        for book_id in student.borrowed_books:

            self.books[book_id].Display()
            print("----------------------")


# ================= MAIN APPLICATION CLASS =================

class LibraryManagementSystem:

    def __init__(self):

        self.library = Library()

        # Temporary objects to call instance methods
        self.librarian_manager = Librarian(
            "", "", "", "", ""
        )

        self.student_manager = Student(
            "", "", "", "", ""
        )

    # View Registered Students
    def View_Students(self):

        print("\n====== REGISTERED STUDENTS ======")

        if not Student.students:
            print("No Students Registered Yet")
            return

        for student in Student.students.values():

            student.Display()
            print("----------------------")

    # Student Dashboard
    def Student_Dashboard(self, student):

        while True:

            print("\n====== STUDENT DASHBOARD ======")
            print("1. View Student Details")
            print("2. View Available Books")
            print("3. Search Books")
            print("4. Allocate Books")
            print("5. Return Books")
            print("6. View Borrowed Books")
            print("7. Logout")

            try:
                choice = int(input("Enter Your Choice: "))

            except ValueError:
                print("Enter Valid Number")
                continue

            if choice == 1:
                student.Display()

            elif choice == 2:
                self.library.Display_Books()

            elif choice == 3:
                self.library.Search_Book()

            elif choice == 4:
                self.library.Allocate_Book(student)

            elif choice == 5:
                self.library.Return_Book(student)

            elif choice == 6:
                self.library.View_Borrowed_Books(student)

            elif choice == 7:
                print("Student Logged Out Successfully!")
                break

            else:
                print("Invalid Choice")

    # Librarian Dashboard
    def Librarian_Dashboard(self, librarian):

        while True:

            print("\n====== LIBRARIAN DASHBOARD ======")
            print("Welcome", librarian.name)

            print("1. Student Registration")
            print("2. Student Login")
            print("3. View Registered Students")
            print("4. View Available Books")
            print("5. Search Books")
            print("6. Logout")

            try:
                choice = int(input("Enter Your Choice: "))

            except ValueError:
                print("Enter Valid Number")
                continue

            if choice == 1:

                self.student_manager.Register()

            elif choice == 2:

                student = self.student_manager.Login()

                if student:
                    self.Student_Dashboard(student)

            elif choice == 3:

                self.View_Students()

            elif choice == 4:

                self.library.Display_Books()

            elif choice == 5:

                self.library.Search_Book()

            elif choice == 6:

                print("Librarian Logged Out Successfully!")
                break

            else:
                print("Invalid Choice")

    # Main Menu
    def Main_Menu(self):

        while True:

            print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
            print("1. Librarian Registration")
            print("2. Librarian Login")
            print("3. Exit")

            try:
                choice = int(input("Enter Your Choice: "))

            except ValueError:
                print("Enter Valid Number")
                continue

            if choice == 1:

                self.librarian_manager.Register()

            elif choice == 2:

                librarian = self.librarian_manager.Login()

                if librarian:
                    self.Librarian_Dashboard(librarian)

            elif choice == 3:

                print("Thank You For Using Library Management System!")
                break

            else:
                print("Invalid Choice")


# ================= MAIN PROGRAM =================

obj = LibraryManagementSystem()
obj.Main_Menu()



--------------------------------------------------------
class Library():
    #all the info in this library:
    def __init__(self):
        self.book={}
        self.student={}
        self.Employers={}
        
        
    def Add_Book(self,obj):
        print(obj.id_no,obj.name)
        self.book[obj.id_no]=obj.name
        print("success")
        
        
    def View_books(self):
        print(self.book)
        
        
    def Add_student(self,obj):
        self.student[obj.std_id]=obj.name
        print(self.student)
        print("success")
        
        
    def View_students(self):
        print(self.student)
        
        
    def Create_emp(self,emp):
        print(emp)
        self.Employers[emp.emp_id]=emp
        print(self.Employers)
        print("employee created succefully")
        
    def Login(self,emp_id):
        if emp_id not in self.Employers:
            print("not valid")
        else:
            employee=self.Employers[emp_id]
            employee.Menu(self)
            print("done")
            
            
            
        
        
        
    
class Book():
    def __init__(self,id_no,name):
        self.id_no=id_no
        self.name=name
        
        
class Student():
    def __init__(self,std_id,name):
        self.std_id=std_id
        self.name=name
        
        
class Employee():
    def __init__(self,emp_id,name):
        self.emp_id=emp_id
        self.name=name
        
    def Menu(self,l):
        while True:
            print("1.Create_student\n2.View_student\n3.Add_book\n4.View_book")
            n=int(input("Enter your choice:"))
            if n==1:
                std_id=int(input("enter your id:"))
                name=input("enter student name:")
                std=Student(std_id,name)
                l.Add_student(std)
                
            elif n==2:
                l.View_students()
                
                
                
                
        
        
l=Library()
while True:
    print("1.Login\n2.Register\n3.exit")
    n=int(input("enter your choice"))
    if n==1:
        emp_id=int(input("enter your id:"))
        l.Login(emp_id)
        
    elif n==2:
        emp_id=int(input("enter emp id:"))
        emp_name=input("enter emp name:")
        emp=Employee(emp_id,emp_name)
        l.Create_emp(emp)
      

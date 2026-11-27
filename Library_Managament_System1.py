import random

class Person:
    def __init__(self,username,phone,email,password):
        self.username=username
        self.phone=phone
        self.email=email
        self.password=password

class Librarian(Person):
    librarians = {}
    
    def __init__(self,username,phone, email,password):
        super().__init__(username,phone,email,password)

    def Register(self):
        print("\n====== LIBRARIAN REGISTRATION ======")

        username = input("Create Username: ")

        if username not in self.librarians:
            password = input("Create Password: ")
            phone = int(input("Enter Phone Number: "))
            email = input("Enter Email: ")

            librarian = Librarian(username, phone, email, password)

            self.librarians[username] = librarian

            print("Librarian Registered Successfully!")
        else:
            print("Username Already Exists!")

    def Login(self):
        print("\n====== LIBRARIAN LOGIN ======")

        username = input("Enter Username: ")

        if username in self.librarians:

            librarian = self.librarians[username]

            password = input("Enter Password: ")

            if librarian.password == password:
                print("Login Successful!")
                print("Welcome", librarian.username)
                return librarian

        print("Invalid Username or Password")
        return None

class Student(Person):
    students = {}

    def __init__(self,student_id,username,phone,email,password):
        super().__init__(username,phone,email,password)
        self.student_id=student_id
        self.borrowed_books=[]

    def Register(self):
        print("\n====== STUDENT REGISTRATION ======")
        username = input("Create Username: ")
        if username not in self.students:
            password = input("Create Password: ")
            phone = int(input("Enter Phone Number: "))
            email = input("Enter Email: ")
            student_id = "STU" + str(random.randint(1000, 9999))

            while student_id in self.students:
                student_id = "STU" + str(random.randint(1000, 9999))

            student = Student(student_id, username, phone, email, password)

            self.students[student_id] = student

            print("\nStudent Registration Successful!")
            print("Your Student ID:", student_id)

        else:
            print("Username Already Exists!")

    def Login(self):
        print("\n====== STUDENT LOGIN ======")

        student_id=input("Enter Student ID: ")
        if student_id in self.students:
            student = self.students[student_id]
            password=input("Enter Password")
            if student.password==password:
                print("Login Successfull")
                print("Welcome",student.username)
                return student

    def Display(self):
        for student_id, student in self.students.items():
            print("Student ID:", student_id)
            print("Username:", student.username)
            print("Phone:", student.phone)
            print("Email:", student.email)
        
class Book:
    def __init__(self,book_id,book_title,author,quantity):

        self.book_id=book_id
        self.book_title=book_title
        self.author=author
        self.quantity=quantity
    def Display(self):
        print("Book ID:", self.book_id)
        print("Book Name:", self.book_title)
        print("Author:", self.author)
        print("Quantity:", self.quantity)



class Library:
    
    def __init__(self):

        self.books = {

            101: Book(101, "Python", "Guido", 5),
            102: Book(102, "Java", "James Gosling", 3),
            103: Book(103, "SQL", "Codd", 4),
            104: Book(104, "HTML", "Tim Berners-Lee", 2),
            105: Book(105, "Data Science", "John", 3)

        }
    def Display_Books(self):
        print("\n====== AVAILABLE BOOKS ======")

        for books in self.books.values():
            if books.quantity>0:
                books.Display()
                print("-----------------------------")

    def Search_Book(self):
        search=input("Enter Book ID or Book Name:")

        found=False

        for book in self.books.values():
            if(search.lower()==str(book.book_id) or search.lower() in book.book_title.lower()):
                book.Display()
                found=True
                break
            
        if not found:

            print("Book not found")

    def Allocate_Book(self, student):

        book_id = int(input("Enter Book ID: "))

        if book_id in self.books:

            book = self.books[book_id]

            if book.quantity > 0:

                if book_id not in student.borrowed_books:

                    book.quantity -= 1
                    student.borrowed_books.append(book_id)

                    print("Book Allocated Successfully!")

                else:
                    print("You Already Borrowed This Book")


            else:
                print("Book Not Available")

        else:
            print("Invalid Book ID")

    def Return_Book(self,student):
        


class Library_Management_System:
    pass

library = Library()

obj1 = Student("", "", 0, "", "")

student=obj1.Register()
student=obj1.Login()


if student:
    library.Allocate_Book(student)

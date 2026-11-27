
# ================= HOSPITAL CLASS =================

class Hospital:

    def __init__(self):

        self.admin_data = {}
        self.doctor_data = {}
        self.patient_data = {}

        self.doctor_id = 101
        self.patient_id = 201

        self.admin = Admin(self)
        self.doctor = Doctor(self)
        self.patient = Patient(self)

    # MAIN MENU

    def Main_Menu(self):

        while True:

            print("\n================================")
            print("   HOSPITAL MANAGEMENT SYSTEM")
            print("================================")

            print("1. Admin")
            print("2. Doctor")
            print("3. Patient")
            print("4. Exit")

            choice = input("Enter Your Choice: ")

            if choice == "1":

                self.admin.Admin_Menu()

            elif choice == "2":

                self.doctor.Doctor_Login()

            elif choice == "3":

                self.patient.Patient_Menu()

            elif choice == "4":

                print("Thank You!")
                break

            else:
                print("Invalid Choice")


# ================= ADMIN CLASS =================

class Admin:

    def __init__(self, hospital):

        self.hospital = hospital

    # ADMIN REGISTRATION

    def Admin_Register(self):

        print("\n===== ADMIN REGISTRATION =====")

        if self.hospital.admin_data:
            print("Admin Already Registered!")
            return

        name = input("Enter Admin Name: ")
        email = input("Enter Email: ")
        password = input("Enter Password: ")

        self.hospital.admin_data[email] = {
            "name": name,
            "password": password
        }

        print("Admin Registered Successfully!")

    # ADMIN LOGIN

    def Admin_Login(self):

        print("\n===== ADMIN LOGIN =====")

        email = input("Enter Email: ")
        password = input("Enter Password: ")

        if email in self.hospital.admin_data:

            if self.hospital.admin_data[email]["password"] == password:

                print("Admin Login Successful!")
                self.Admin_Dashboard()

            else:
                print("Incorrect Password")

        else:
            print("Admin Not Registered")

    # ADMIN DASHBOARD

    def Admin_Dashboard(self):

        while True:

            print("\n===== ADMIN DASHBOARD =====")

            print("1. Add Doctor")
            print("2. View Doctors")
            print("3. Logout")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.Add_Doctor()

            elif choice == "2":
                self.View_Doctors()

            elif choice == "3":
                print("Admin Logged Out!")
                break

            else:
                print("Invalid Choice")

    # ADD DOCTOR

    def Add_Doctor(self):

        print("\n===== ADD DOCTOR =====")

        name = input("Enter Doctor Name: ")
        specialization = input("Enter Specialization: ")
        phone = input("Enter Phone Number: ")
        password = input("Create Password: ")

        doctor_id = self.hospital.doctor_id
        self.hospital.doctor_id += 1

        self.hospital.doctor_data[doctor_id] = {
            "name": name,
            "specialization": specialization,
            "phone": phone,
            "password": password
        }

        print("Doctor Added Successfully!")
        print("Doctor ID:", doctor_id)

    # VIEW DOCTORS

    def View_Doctors(self):

        print("\n===== DOCTOR DETAILS =====")

        if not self.hospital.doctor_data:
            print("No Doctors Available")
            return

        for doctor_id, details in self.hospital.doctor_data.items():

            doctor_details = {
                "Doctor ID": doctor_id,
                "Name": details["name"],
                "Specialization": details["specialization"],
                "Phone": details["phone"]
            }

            print(doctor_details)

    # ADMIN MENU

    def Admin_Menu(self):

        while True:

            print("\n===== ADMIN MENU =====")
            print("1. Register")
            print("2. Login")
            print("3. Back")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.Admin_Register()

            elif choice == "2":
                self.Admin_Login()

            elif choice == "3":
                break

            else:
                print("Invalid Choice")


# ================= DOCTOR CLASS =================

class Doctor:

    def __init__(self, hospital):

        self.hospital = hospital

    # DOCTOR LOGIN

    def Doctor_Login(self):

        print("\n===== DOCTOR LOGIN =====")

        try:
            doctor_id = int(input("Enter Doctor ID: "))
        except ValueError:
            print("Enter Valid Doctor ID")
            return

        password = input("Enter Password: ")

        if doctor_id in self.hospital.doctor_data:

            if self.hospital.doctor_data[doctor_id]["password"] == password:

                print("Doctor Login Successful!")
                self.Doctor_Dashboard(doctor_id)

            else:
                print("Incorrect Password")

        else:
            print("Doctor Not Found")

    # DOCTOR DASHBOARD

    def Doctor_Dashboard(self, doctor_id):

        while True:

            print("\n===== DOCTOR DASHBOARD =====")
            print("1. View Doctor Details")
            print("2. Logout")

            choice = input("Enter Your Choice: ")

            if choice == "1":

                doctor = self.hospital.doctor_data[doctor_id]

                doctor_details = {
                    "Doctor ID": doctor_id,
                    "Name": doctor["name"],
                    "Specialization": doctor["specialization"],
                    "Phone": doctor["phone"]
                }

                print("\n===== DOCTOR DETAILS =====")
                print(doctor_details)

            elif choice == "2":

                print("Doctor Logged Out!")
                break

            else:
                print("Invalid Choice")


# ================= PATIENT CLASS =================

class Patient:

    def __init__(self, hospital):

        self.hospital = hospital

    # PATIENT REGISTRATION

    def Patient_Register(self):

        print("\n===== PATIENT REGISTRATION =====")

        name = input("Enter Patient Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        phone = input("Enter Phone Number: ")
        password = input("Create Password: ")

        patient_id = self.hospital.patient_id
        self.hospital.patient_id += 1

        self.hospital.patient_data[patient_id] = {
            "name": name,
            "age": age,
            "gender": gender,
            "phone": phone,
            "password": password
        }

        print("Patient Registered Successfully!")
        print("Patient ID:", patient_id)

    # PATIENT LOGIN

    def Patient_Login(self):

        print("\n===== PATIENT LOGIN =====")

        try:
            patient_id = int(input("Enter Patient ID: "))
        except ValueError:
            print("Enter Valid Patient ID")
            return

        password = input("Enter Password: ")

        if patient_id in self.hospital.patient_data:

            if self.hospital.patient_data[patient_id]["password"] == password:

                print("Patient Login Successful!")
                self.Patient_Dashboard(patient_id)

            else:
                print("Incorrect Password")

        else:
            print("Patient Not Found")

    # PATIENT DASHBOARD

    def Patient_Dashboard(self, patient_id):

        while True:

            print("\n===== PATIENT DASHBOARD =====")

            print("1. View Patient Details")
            print("2. View Available Doctors")
            print("3. Logout")

            choice = input("Enter Your Choice: ")

            if choice == "1":

                patient = self.hospital.patient_data[patient_id]

                patient_details = {
                    "Patient ID": patient_id,
                    "Name": patient["name"],
                    "Age": patient["age"],
                    "Gender": patient["gender"],
                    "Phone": patient["phone"]
                }

                print("\n===== PATIENT DETAILS =====")
                print(patient_details)

            elif choice == "2":

                self.hospital.admin.View_Doctors()

            elif choice == "3":

                print("Patient Logged Out!")
                break

            else:
                print("Invalid Choice")

    # PATIENT MENU

    def Patient_Menu(self):

        while True:

            print("\n===== PATIENT MENU =====")
            print("1. Register")
            print("2. Login")
            print("3. Back")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.Patient_Register()

            elif choice == "2":
                self.Patient_Login()

            elif choice == "3":
                break

            else:
                print("Invalid Choice")


# ================= OBJECT CREATION =================

hospital = Hospital()
hospital.Main_Menu()

import os
import csv
import smtplib
from email.mime.text import MIMEText


# ================= EMAIL AUTOMATION =================
class EmailService:
    def __init__(self, hospital):
        self.hospital = hospital

    def Send_Email(self, receiver, subject, message):
        # The registered Admin Gmail address is used as the sender.
        sender = next(iter(self.hospital.admin_data), None)

        # Add a NEW Gmail App Password belonging to the Admin Gmail account here.
        # Do not reuse an App Password that has been shared publicly.
        password = "lgmc krbs pzpn ulnp"

        if not receiver:
            print("Patient email address is not available. Email not sent.")
            return

        if not sender:
            print("Please register the Admin before sending emails.")
            return

        if password == "PASTE_NEW_ADMIN_GMAIL_APP_PASSWORD_HERE":
            print("Please add the Admin Gmail App Password in EmailService.")
            return

        msg = MIMEText(message)
        msg["From"] = sender
        msg["To"] = receiver
        msg["Subject"] = subject

        try:
            # Connect to Gmail SMTP server using the same method as your example.
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, receiver, msg.as_string())
            print("Email sent successfully to", receiver)
            server.quit()
        except Exception as e:
            print("Email sending failed:", e)
            try:
                server.quit()
            except Exception:
                pass

# ================= HOSPITAL CLASS =================
class Hospital:
    def __init__(self):
        os.makedirs("Hospital_Data", exist_ok=True)
        self.admin_file = "Hospital_Data/admin.csv"
        self.doctor_file = "Hospital_Data/doctors.csv"
        self.patient_file = "Hospital_Data/patients.csv"
        self.appointment_file = "Hospital_Data/appointments.csv"
        self.record_file = "Hospital_Data/medical_records.csv"
        self.billing_file = "Hospital_Data/billing.csv"
        self.admin_data = {}
        self.doctor_data = {}
        self.patient_data = {}
        self.appointment_data = {}
        self.medical_data = {}
        self.billing_data = {}
        self.Load_Data()
        self.email = EmailService(self)
        # Set the next ID based on the existing data
        if self.doctor_data:
            self.doctor_id = max(self.doctor_data) + 1
        else:
            self.doctor_id = 101
        if self.patient_data:
            self.patient_id = max(self.patient_data) + 1
        else:
            self.patient_id = 201
        if self.appointment_data:
            self.appointment_id = max(self.appointment_data) + 1
        else:
            self.appointment_id = 301
        if self.medical_data:
            self.record_id = max(self.medical_data) + 1
        else:
            self.record_id = 401
        if self.billing_data:
            self.bill_id = max(self.billing_data) + 1
        else:
            self.bill_id = 501
        self.admin = Admin(self)
        self.doctor = Doctor(self)
        self.patient = Patient(self)
    # ================= CSV METHODS =================
    def Find_Next_ID(self, data, start_id):
        new_id = start_id

        while new_id in data:
            new_id += 1

        return new_id

    def Load_File(self, filename):
        if not os.path.exists(filename):
            return []
        with open(filename, "r", newline="") as f:
            reader = csv.DictReader(f)
            data = []
            for row in reader:
                data.append(row)
            return data
    def Save_File(self, filename, fields, data):
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(data)
    def Load_Data(self):
        # Admin
        for d in self.Load_File(self.admin_file):
            self.admin_data[d["email"]] = {
                "name": d["name"],
                "password": d["password"]
            }
        # Doctors
        for d in self.Load_File(self.doctor_file):
            self.doctor_data[int(d["doctor_id"])] = {
                "name": d["name"],
                "specialization": d["specialization"],
                "phone": d["phone"],
                "password": d["password"],
                "availability": d["availability"],
                "fee": float(d["fee"])
            }
        # Patients
        for d in self.Load_File(self.patient_file):
            self.patient_data[int(d["patient_id"])] = {
                "name": d["name"],
                "age": d["age"],
                "gender": d["gender"],
                "phone": d["phone"],
                "email": d.get("email", ""),
                "password": d["password"]
            }
        # Appointments
        for d in self.Load_File(self.appointment_file):
            self.appointment_data[int(d["appointment_id"])] = {
                "patient_id": int(d["patient_id"]),
                "doctor_id": int(d["doctor_id"]),
                "date": d["date"],
                "time": d["time"],
                "emergency": d["emergency"],
                "status": d["status"]
            }
        # Medical Records
        for d in self.Load_File(self.record_file):
            self.medical_data[int(d["record_id"])] = {
                "appointment_id": int(d["appointment_id"]),
                "patient_id": int(d["patient_id"]),
                "doctor_id": int(d["doctor_id"]),
                "diagnosis": d["diagnosis"],
                "prescription": d["prescription"]
            }
        # Bills
        for d in self.Load_File(self.billing_file):
            self.billing_data[int(d["bill_id"])] = {
                "appointment_id": int(d["appointment_id"]),
                "patient_id": int(d["patient_id"]),
                "consultation_fee": float(d["consultation_fee"]),
                "medicine_fee": float(d["medicine_fee"]),
                "total": float(d["total"]),
                "status": d["status"]
            }
    def Save_Admin(self):
        data = []
        for email, admin in self.admin_data.items():
            data.append({
                "name": admin["name"],
                "email": email,
                "password": admin["password"]
            })
        self.Save_File(
            self.admin_file, ["name", "email", "password"], data
        )
    def Save_Doctors(self):
        data = []
        for k, v in self.doctor_data.items():
            data.append({
                "doctor_id": k,
                "name": v["name"],
                "specialization": v["specialization"],
                "phone": v["phone"],
                "password": v["password"],
                "availability": v["availability"],
                "fee": v["fee"]
            })
        self.Save_File(self.doctor_file, [
            "doctor_id", "name", "specialization", "phone",
            "password", "availability", "fee"
        ], data)
    def Save_Patients(self):
        data = []
        for k, v in self.patient_data.items():
            data.append({
                "patient_id": k,
                "name": v["name"],
                "age": v["age"],
                "gender": v["gender"],
                "phone": v["phone"],
                "email": v.get("email", ""),
                "password": v["password"]
            })
        self.Save_File(self.patient_file, [
            "patient_id", "name", "age", "gender", "phone", "email", "password"
        ], data)
    def Save_Appointments(self):
        data = []
        for k, v in self.appointment_data.items():
            data.append({
                "appointment_id": k,
                "patient_id": v["patient_id"],
                "doctor_id": v["doctor_id"],
                "date": v["date"],
                "time": v["time"],
                "emergency": v["emergency"],
                "status": v["status"]
            })
        self.Save_File(self.appointment_file, [
            "appointment_id", "patient_id", "doctor_id",
            "date", "time", "emergency", "status"
        ], data)
    def Save_Records(self):
        data = []
        for k, v in self.medical_data.items():
            data.append({
                "record_id": k,
                "appointment_id": v["appointment_id"],
                "patient_id": v["patient_id"],
                "doctor_id": v["doctor_id"],
                "diagnosis": v["diagnosis"],
                "prescription": v["prescription"]
            })
        self.Save_File(self.record_file, [
            "record_id", "appointment_id", "patient_id",
            "doctor_id", "diagnosis", "prescription"
        ], data)
    def Save_Bills(self):
        data = []
        for k, v in self.billing_data.items():
            data.append({
                "bill_id": k,
                "appointment_id": v["appointment_id"],
                "patient_id": v["patient_id"],
                "consultation_fee": v["consultation_fee"],
                "medicine_fee": v["medicine_fee"],
                "total": v["total"],
                "status": v["status"]
            })
        self.Save_File(self.billing_file, [
            "bill_id", "appointment_id", "patient_id",
            "consultation_fee", "medicine_fee", "total", "status"
        ], data)
    # ================= MAIN MENU =================
    def Main_Menu(self):
        while True:
            print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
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
    def Admin_Menu(self):
        while True:
            print("\n===== ADMIN MENU =====")
            print("1. Register")
            print("2. Login")
            print("3. Back")
            choice = input("Enter Choice: ")
            if choice == "1":
                self.Register()
            elif choice == "2":
                if self.Login():
                    self.Admin_Dashboard()
            elif choice == "3":
                break
            else:
                print("Invalid Choice")
    def Register(self):
        if self.hospital.admin_data:
            print("Admin Already Registered")
            return
        name = input("Enter Name: ")
        email = input("Enter Email: ")
        if email in self.hospital.admin_data:
            print("Email Already Exists")
            return
        password = input("Enter Password: ")
        self.hospital.admin_data[email] = {
            "name": name,
            "password": password
        }
        self.hospital.Save_Admin()
        print("Admin Registered Successfully")
    def Login(self):
        email = input("Enter Email: ")
        password = input("Enter Password: ")
        admin = self.hospital.admin_data.get(email)
        if admin and admin["password"] == password:
            print("Admin Login Successful")
            return True
        print("Invalid Login Details")
        return False
    def Admin_Dashboard(self):
        while True:
            print("\n===== ADMIN DASHBOARD =====")
            print("1. Add Doctor")
            print("2. View Doctors")
            print("3. Search Doctor")
            print("4. Remove Doctor")
            print("5. View Patients")
            print("6. View Appointments")
            print("7. View Revenue")
            print("8. Logout")
            choice = input("Enter Choice: ")
            if choice == "1":
                self.Add_Doctor()
            elif choice == "2":
                self.View_Doctors()
            elif choice == "3":
                self.Search_Doctor()
            elif choice == "4":
                self.Remove_Doctor()
            elif choice == "5":
                self.View_Patients()
            elif choice == "6":
                self.View_Appointments()
            elif choice == "7":
                self.View_Revenue()
            elif choice == "8":
                print("Admin Logged Out")
                break
            else:
                print("Invalid Choice")
    def Add_Doctor(self):
        h = self.hospital
        name = input("Enter Doctor Name: ")
        specialization = input("Enter Specialization: ")
        phone = input("Enter Phone: ")
        password = input("Create Password: ")
        availability = input("Enter Availability: ")
        try:
            fee = float(input("Enter Consultation Fee: "))
            if fee < 0:
                print("Fee cannot be negative")
                return
        except ValueError:
            print("Enter Valid Fee")
            return
        did = h.Find_Next_ID(h.doctor_data, 101)
        h.doctor_data[did] = {
            "name": name,
            "specialization": specialization,
            "phone": phone,
            "password": password,
            "availability": availability,
            "fee": fee
        }
        h.doctor_id = h.Find_Next_ID(h.doctor_data, 101)
        h.Save_Doctors()
        print("Doctor Added Successfully")
        print("Doctor ID:", did)
    def View_Doctors(self):
        for did, d in self.hospital.doctor_data.items():
            print("\nDoctor ID:", did)
            print("Name:", d["name"])
            print("Specialization:", d["specialization"])
            print("Phone:", d["phone"])
            print("Availability:", d["availability"])
            print("Fee:", d["fee"])
        if not self.hospital.doctor_data:
            print("No Doctors Available")
    def Search_Doctor(self):
        name = input("Enter Doctor Name: ").lower()
        for did, d in self.hospital.doctor_data.items():
            if name in d["name"].lower():
                print("Doctor ID:", did)
                print(d)
    def Remove_Doctor(self):
        try:
            did = int(input("Enter Doctor ID: "))
        except ValueError:
            print("Invalid Doctor ID")
            return
        h = self.hospital
        if did not in h.doctor_data:
            print("Doctor Not Found")
            return
        for a in h.appointment_data.values():
            if a["doctor_id"] == did and a["status"] in ["Pending", "Accepted"]:
                print("Doctor Has Active Appointments")
                return
        del h.doctor_data[did]
        h.Save_Doctors()
        print("Doctor Removed Successfully")
    def View_Patients(self):
        for pid, p in self.hospital.patient_data.items():
            print("\nPatient ID:", pid)
            print(p)
        if not self.hospital.patient_data:
            print("No Patients Available")
    def View_Appointments(self):
        for aid, a in self.hospital.appointment_data.items():
            print("\nAppointment ID:", aid)
            print(a)
        if not self.hospital.appointment_data:
            print("No Appointments Available")
    def View_Revenue(self):
        total = 0
        for bill in self.hospital.billing_data.values():
            if bill["status"] == "Paid":
                total = total + bill["total"]
        print("Total Revenue:", total)
# ================= DOCTOR CLASS =================
class Doctor:
    def __init__(self, hospital):
        self.hospital = hospital
    def Doctor_Login(self):
        try:
            did = int(input("Enter Doctor ID: "))
        except ValueError:
            print("Invalid Doctor ID")
            return
        password = input("Enter Password: ")
        doctor = self.hospital.doctor_data.get(did)
        if doctor and doctor["password"] == password:
            print("Doctor Login Successful")
            self.Doctor_Dashboard(did)
        else:
            print("Invalid Login Details")
    def Doctor_Dashboard(self, did):
        while True:
            print("\n===== DOCTOR DASHBOARD =====")
            print("1. View Profile")
            print("2. View Appointments")
            print("3. Accept/Reject Appointment")
            print("4. View Patients")
            print("5. Add Diagnosis and Prescription")
            print("6. View Medical Records")
            print("7. Logout")
            choice = input("Enter Choice: ")
            if choice == "1":
                print(self.hospital.doctor_data[did])
            elif choice == "2":
                self.View_Appointments(did)
            elif choice == "3":
                self.Update_Appointment(did)
            elif choice == "4":
                self.View_Patients(did)
            elif choice == "5":
                self.Add_Medical_Record(did)
            elif choice == "6":
                self.View_Medical_Records(did)
            elif choice == "7":
                print("Doctor Logged Out")
                break
            else:
                print("Invalid Choice")
    def View_Appointments(self, did):
        found = False
        for aid, a in self.hospital.appointment_data.items():
            if a["doctor_id"] == did:
                print("\nAppointment ID:", aid)
                print(a)
                found = True
        if not found:
            print("No Appointments Found")
    def Update_Appointment(self, did):
        self.View_Appointments(did)
        try:
            aid = int(input("Enter Appointment ID: "))
        except ValueError:
            print("Invalid ID")
            return
        h = self.hospital
        if aid not in h.appointment_data or h.appointment_data[aid]["doctor_id"] != did:
            print("Appointment Not Found")
            return
        print("1. Accept")
        print("2. Reject")
        choice = input("Enter Choice: ")
        if choice == "1":
            h.appointment_data[aid]["status"] = "Accepted"
        elif choice == "2":
            h.appointment_data[aid]["status"] = "Rejected"
        else:
            print("Invalid Choice")
            return
        h.Save_Appointments()
        print("Appointment Status Updated")

        appointment = h.appointment_data[aid]
        patient = h.patient_data.get(appointment["patient_id"])
        doctor = h.doctor_data[did]
        if patient:
            h.email.Send_Email(
                patient.get("email", ""),
                "Appointment Status Updated",
                f"Hello {patient['name']},\n\n"
                "Your appointment status has been updated.\n\n"
                f"Appointment ID: {aid}\n"
                f"Doctor Name: {doctor['name']}\n"
                f"Date: {appointment['date']}\n"
                f"Time: {appointment['time']}\n"
                f"Status: {appointment['status']}\n\nThank you."
            )
    def View_Patients(self, did):
        h = self.hospital
        found = False
        for a in h.appointment_data.values():
            if a["doctor_id"] == did:
                pid = a["patient_id"]
                if pid in h.patient_data:
                    print("\nPatient ID:", pid)
                    print(h.patient_data[pid])
                    found = True
        if not found:
            print("No Patients Found")
    def Add_Medical_Record(self, did):
        h = self.hospital
        self.View_Appointments(did)
        try:
            aid = int(input("Enter Appointment ID: "))
        except ValueError:
            print("Invalid ID")
            return
        if aid not in h.appointment_data:
            print("Appointment Not Found")
            return
        a = h.appointment_data[aid]
        if a["doctor_id"] != did or a["status"] != "Accepted":
            print("Only accepted appointments can receive medical records")
            return
        for record in h.medical_data.values():
            if record["appointment_id"] == aid:
                print("Medical Record Already Exists")
                return
        diagnosis = input("Enter Diagnosis: ")
        prescription = input("Enter Prescription: ")
        rid = h.record_id
        h.medical_data[rid] = {
            "appointment_id": aid,
            "patient_id": a["patient_id"],
            "doctor_id": did,
            "diagnosis": diagnosis,
            "prescription": prescription
        }
        h.record_id += 1
        h.Save_Records()
        print("Medical Record Added Successfully")
        self.Generate_Bill(aid, a["patient_id"], did)
    def Generate_Bill(self, aid, pid, did):
        h = self.hospital
        try:
            medicine_fee = float(input("Enter Medicine Fee: "))
            if medicine_fee < 0:
                print("Invalid Medicine Fee")
                return
        except ValueError:
            print("Invalid Fee")
            return
        consultation_fee = h.doctor_data[did]["fee"]
        total = consultation_fee + medicine_fee
        bid = h.bill_id
        h.billing_data[bid] = {
            "appointment_id": aid,
            "patient_id": pid,
            "consultation_fee": consultation_fee,
            "medicine_fee": medicine_fee,
            "total": total,
            "status": "Unpaid"
        }
        h.bill_id += 1
        h.Save_Bills()
        print("Bill Generated Successfully")
        print("Bill ID:", bid)
        print("Total Amount:", total)
    def View_Medical_Records(self, did):
        found = False
        for rid, r in self.hospital.medical_data.items():
            if r["doctor_id"] == did:
                print("\nRecord ID:", rid)
                print(r)
                found = True
        if not found:
            print("No Medical Records Found")
# ================= PATIENT CLASS =================
class Patient:
    def __init__(self, hospital):
        self.hospital = hospital
    def Patient_Menu(self):
        while True:
            print("\n===== PATIENT MENU =====")
            print("1. Register")
            print("2. Login")
            print("3. Back")
            choice = input("Enter Choice: ")
            if choice == "1":
                self.Register()
            elif choice == "2":
                self.Login()
            elif choice == "3":
                break
            else:
                print("Invalid Choice")
    def Register(self):
        h = self.hospital
        name = input("Enter Name: ")
        try:
            age = int(input("Enter Age: "))
            if age < 1 or age > 120:
                print("Enter Valid Age")
                return
        except ValueError:
            print("Enter Valid Age")
            return
        gender = input("Enter Gender: ")
        phone = input("Enter Phone: ")
        if not phone.isdigit() or len(phone) != 10:
            print("Enter Valid 10 Digit Phone Number")
            return
        email = input("Enter Email: ").strip()
        if not email or "@" not in email or "." not in email.split("@")[-1]:
            print("Enter a Valid Email Address")
            return
        password = input("Create Password: ")
        pid = h.Find_Next_ID(h.patient_data, 201)
        h.patient_data[pid] = {
            "name": name,
            "age": str(age),
            "gender": gender,
            "phone": phone,
            "email": email,
            "password": password
        }
        h.patient_id = h.Find_Next_ID(h.patient_data, 201)
        h.Save_Patients()
        print("Patient Registered Successfully")
        print("Your Patient ID:", pid)

        h.email.Send_Email(
            email,
            "Hospital Registration Successful",
            f"Hello {name},\n\n"
            "Welcome to our Hospital Management System!\n"
            "Your registration was successful.\n\n"
            f"Your Patient ID: {pid}\n"
            "Please use this ID to log in.\n\nThank you."
        )
    def Login(self):
        try:
            pid = int(input("Enter Patient ID: "))
        except ValueError:
            print("Invalid Patient ID")
            return
        password = input("Enter Password: ")
        patient = self.hospital.patient_data.get(pid)
        if patient and patient["password"] == password:
            print("Patient Login Successful")
            self.Patient_Dashboard(pid)
        else:
            print("Invalid Login Details")
    def Patient_Dashboard(self, pid):
        while True:
            print("\n===== PATIENT DASHBOARD =====")
            print("1. View Patient Details")
            print("2. Update Profile")
            print("3. View Doctors")
            print("4. Search Doctor")
            print("5. Book Appointment")
            print("6. Cancel Appointment")
            print("7. Appointment History")
            print("8. Medical Records")
            print("9. View Bills and Pay")
            print("10. Logout")
            choice = input("Enter Choice: ")
            if choice == "1":
                print(self.hospital.patient_data[pid])
            elif choice == "2":
                self.Update_Profile(pid)
            elif choice == "3":
                self.View_Doctors()
            elif choice == "4":
                self.Search_Doctor()
            elif choice == "5":
                self.Book_Appointment(pid)
            elif choice == "6":
                self.Cancel_Appointment(pid)
            elif choice == "7":
                self.Appointment_History(pid)
            elif choice == "8":
                self.View_Medical_Records(pid)
            elif choice == "9":
                self.View_Bills(pid)
            elif choice == "10":
                print("Patient Logged Out")
                break
            else:
                print("Invalid Choice")
    def Update_Profile(self, pid):
        h = self.hospital
        print("1. Update Name")
        print("2. Update Phone")
        choice = input("Enter Choice: ")
        if choice == "1":
            h.patient_data[pid]["name"] = input("Enter New Name: ")
        elif choice == "2":
            phone = input("Enter New Phone: ")
            if not phone.isdigit() or len(phone) != 10:
                print("Invalid Phone Number")
                return
            h.patient_data[pid]["phone"] = phone
        else:
            print("Invalid Choice")
            return
        h.Save_Patients()
        print("Profile Updated Successfully")
    def View_Doctors(self):
        for did, d in self.hospital.doctor_data.items():
            print("\nDoctor ID:", did)
            print(d)
        if not self.hospital.doctor_data:
            print("No Doctors Available")
    def Search_Doctor(self):
        name = input("Enter Doctor Name: ").lower()
        found = False
        for did, d in self.hospital.doctor_data.items():
            if name in d["name"].lower():
                print("Doctor ID:", did)
                print(d)
                found = True
        if not found:
            print("Doctor Not Found")
    def Book_Appointment(self, pid):
        h = self.hospital
        self.View_Doctors()
        try:
            did = int(input("Enter Doctor ID: "))
        except ValueError:
            print("Invalid Doctor ID")
            return
        if did not in h.doctor_data:
            print("Doctor Not Found")
            return
        date = input("Enter Date (YYYY-MM-DD): ")
        time = input("Enter Time: ")
        emergency = input("Emergency? (Yes/No): ")
        for a in h.appointment_data.values():
            if (a["doctor_id"] == did and
                a["date"] == date and
                a["time"] == time and
                a["status"] in ["Pending", "Accepted"]):
                print("Doctor Already Has An Appointment At This Time")
                return
        aid = h.appointment_id
        h.appointment_data[aid] = {
            "patient_id": pid,
            "doctor_id": did,
            "date": date,
            "time": time,
            "emergency": emergency,
            "status": "Pending"
        }
        h.appointment_id += 1
        h.Save_Appointments()
        print("Appointment Booked Successfully")
        print("Appointment ID:", aid)

        patient = h.patient_data[pid]
        doctor = h.doctor_data[did]
        h.email.Send_Email(
            patient.get("email", ""),
            "Appointment Booking Confirmation",
            f"Hello {patient['name']},\n\n"
            "Your appointment has been booked successfully.\n\n"
            f"Appointment ID: {aid}\n"
            f"Doctor Name: {doctor['name']}\n"
            f"Specialization: {doctor['specialization']}\n"
            f"Date: {date}\n"
            f"Time: {time}\n"
            "Status: Pending\n\n"
            "Please wait for doctor approval.\n\nThank you."
        )
    def Cancel_Appointment(self, pid):
        self.Appointment_History(pid)
        try:
            aid = int(input("Enter Appointment ID: "))
        except ValueError:
            print("Invalid ID")
            return
        h = self.hospital
        if aid not in h.appointment_data:
            print("Appointment Not Found")
            return
        a = h.appointment_data[aid]
        if a["patient_id"] != pid:
            print("Invalid Appointment")
            return
        if a["status"] not in ["Pending", "Accepted"]:
            print("Appointment Cannot Be Cancelled")
            return
        a["status"] = "Cancelled"
        h.Save_Appointments()
        print("Appointment Cancelled Successfully")
    def Appointment_History(self, pid):
        found = False
        for aid, a in self.hospital.appointment_data.items():
            if a["patient_id"] == pid:
                print("\nAppointment ID:", aid)
                print(a)
                found = True
        if not found:
            print("No Appointment History")
    def View_Medical_Records(self, pid):
        found = False
        for rid, r in self.hospital.medical_data.items():
            if r["patient_id"] == pid:
                print("\nRecord ID:", rid)
                print(r)
                found = True
        if not found:
            print("No Medical Records Found")
    def View_Bills(self, pid):
        h = self.hospital
        found = False
        for bid, b in h.billing_data.items():
            if b["patient_id"] == pid:
                print("\nBill ID:", bid)
                print(b)
                found = True
        if not found:
            print("No Bills Found")
            return
        try:
            bid = int(input("Enter Bill ID to Pay (0 to Back): "))
        except ValueError:
            print("Invalid Bill ID")
            return
        if bid == 0:
            return
        if bid not in h.billing_data or h.billing_data[bid]["patient_id"] != pid:
            print("Bill Not Found")
            return
        bill = h.billing_data[bid]
        if bill["status"] == "Paid":
            print("Bill Already Paid")
            return
        print("Total Amount:", bill["total"])
        confirm = input("Confirm Payment? (Yes/No): ")
        if confirm.lower() == "yes":
            bill["status"] = "Paid"
            h.Save_Bills()
            print("Payment Successful")
        else:
            print("Payment Cancelled")
# ================= RUN PROGRAM =================
hospital = Hospital()
hospital.Main_Menu()

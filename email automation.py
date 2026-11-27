#smtp --->simple mail transfer protocol
'''
import smtplib
from email.mime.text import MIMEText

#print(help(smtplib))

#to connect with server:
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()


#user -details:
From="pavanipolisetty514@gmail.com"
password="lgmc krbs pzpn ulnp"


#login to server
server.login(From,password)


To="eekshithapolisetty2306@gmail.com"
subject="python email automation"
info="Hii eekshitha how are you///"

msg=MIMEText(info)
msg["from"]=From

msg["subject"]=subject
msg["to"]=To


#send to mail
server.sendmail(From,To,msg.as_string())
print("success")

server.quit()


#For multiple users
#smtp --->simple mail transfer protocol
import smtplib
from email.mime.text import MIMEText

#print(help(smtplib))

#to connect with server:
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()


#user -details:
From="gopikrishna@codegnan.com"
password="sfaj poxb rnbi feqt"


#login to server
server.login(From,password)


To=["pavanipolisetty514@gmail.com","lalithaputsala03@gmail.com","kavyasri.akavarapu@gmail.com","singamsetty.lasya@gmail.com"]
subject="MURUSU"
info=" YOU got a 10 lpa job \n role: python full stack developer  "


for users in To:
    msg=MIMEText(info)
    msg["from"]=From


    msg["subject"]=subject
    msg["to"]=users


    #send to mail
    server.sendmail(From,users,msg.as_string())
    print(f"mail succefully sent  to {users}")

server.quit()


'''




import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders



server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()

username="pavanipolisetty514@gmail.com"
password="lgmc krbs pzpn ulnp"


server.login(username,password)

to="eekshithapolisetty2306@gmail.com"
subject="python content"
matter="use the below file"


msg=MIMEMultipart()
msg["from"]=username
msg["to"]=to
msg["subject"]=subject

msg.attach(MIMEText(matter))

img=r"C:/Users/Pavani Polisetty/OneDrive/Desktop/Python Practice/email automation.py"

file=open(img,"rb")
attachment=MIMEBase("application","octet-stream")



attachment.set_payload(file.read())

encoders.encode_base64(attachment)

attachment.add_header("Content-Disposition",f"attachment;filename ={img}")

msg.attach(attachment)

print("done")

server.sendmail(username,to,msg.as_string())
print("success")


server.quit()







































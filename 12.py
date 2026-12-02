import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from pystyle import Colorate, Colors, Center

os.system('cls' if os.name == 'nt' else 'clear')

banner = """
████████╗ █████╗ ██╗   ██╗██╗      ██████╗ ██████╗ 
╚══██╔══╝██╔══██╗╚██╗ ██╔╝██║     ██╔═══██╗██╔══██╗
   ██║   ███████║ ╚████╔╝ ██║     ██║   ██║██████╔╝
   ██║   ██╔══██║  ╚██╔╝  ██║     ██║   ██║██╔══██╗
   ██║   ██║  ██║   ██║   ███████╗╚██████╔╝██║  ██║
   ╚═╝   ╚═╝  ╚═╝   ╚═╝   ╚══════╝ ╚═════╝ ╚═╝  ╚═╝
                                                   
███████╗██████╗  █████╗ ███╗   ███╗                
██╔════╝██╔══██╗██╔══██╗████╗ ████║                
███████╗██████╔╝███████║██╔████╔██║                
╚════██║██╔═══╝ ██╔══██║██║╚██╔╝██║                
███████║██║     ██║  ██║██║ ╚═╝ ██║                
╚══════╝╚═╝     ╚═╝  ╚═╝╚═╝     ╚═╝                
                                                   
"""
print(Colorate.Vertical(Colors.blue_to_red, banner))
main = """
╔══════════════════════════════════╗
║##################################║
║ [1] send email                   ║
║                                  ║
║ [99] exit                        ║
║                                  ║
║ (add emails in senders var)      ║
║##################################║
╚══════════════════════════════════╝"""
print(Colorate.Vertical(Colors.blue_to_red, main))
def send_email(sender_email, sender_password, receiver_email, message):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg['Subject'] = theme
        msg.attach(MIMEText(message, 'plain'))
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()
        print(Colorate.Horizontal(Colors.red_to_blue, f"sended from {sender_email} to {receiver_email}!"))
    except Exception as e:
        print(Colorate.Horizontal(Colors.red_to_blue, f"error while sending from {sender_email} to {receiver_email}"))
senders ={

}

def main():
    while True:
        command = input(Colorate.Horizontal(Colors.red_to_blue, "\nchoose: "))
        if command == "1":
            gmail = input(Colorate.Horizontal(Colors.red_to_blue, "email: "))
            theme = input(Colorate.Horizontal(Colors.red_to_blue, "Enter subject: "))
            receivers = [f'{gmail}']
            message = input('Text: ')
            for sender_email, sender_password in senders.items():
                for receiver_email in receivers:
                    send_email(sender_email, sender_password, receiver_email, message)
        elif command == "99":
            print(Colorate.Horizontal(Colors.red_to_blue, "exit.."))
            os.system("python main.py")
            break
        else:
            print(Colorate.Horizontal(Colors.red_to_blue, "invalid choice"))

if __name__ == "__main__":
    main()

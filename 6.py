import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time
from pystyle import Colors, Colorate
import subprocess
import os 
import random

senders = {
    
}
receivers = ['sms@telegram.org', 'dmca@telegram.org', 'abuse@telegram.org',
             'sticker@telegram.org', 'support@telegram.org']
receiver = random.choice(receivers)
def logo():

     os.system('cls' if os.name == 'nt' else 'clear')

     print(Colorate.Horizontal(Colors.blue_to_red, """
                               
    ████████╗░█████╗░██╗░░░██╗██╗░░░░░░█████╗░██████╗░
    ╚══██╔══╝██╔══██╗╚██╗░██╔╝██║░░░░░██╔══██╗██╔══██╗
    ░░░██║░░░███████║░╚████╔╝░██║░░░░░██║░░██║██████╔╝
    ░░░██║░░░██╔══██║░░╚██╔╝░░██║░░░░░██║░░██║██╔══██╗
     ░░██║░░░██║░░██║░░░██║░░░███████╗╚█████╔╝██║░░██║
    ░░░╚═╝░░░╚═╝░░╚═╝░░░╚═╝░░░╚══════╝░╚════╝░╚═╝░░╚═╝

            ░██████╗███╗░░██╗░█████╗░░██████╗
            ██╔════╝████╗░██║██╔══██╗██╔════╝
            ╚█████╗░██╔██╗██║██║░░██║╚█████╗░
             ╚═══██╗██║╚████║██║░░██║░╚═══██╗
            ██████╔╝██║░╚███║╚█████╔╝██████╔╝
            ╚═════╝░╚═╝░░╚══╝░╚════╝░╚═════╝░
            ╔══════════════════════════════════╗
            ║##################################║
            ║           [1] acc snos           ║
            ║                                  ║
            ║         [2] chanel snos          ║
            ║                                  ║
            ║           [99] exit              ║
            ║    (add mails in senders var)    ║
            ║##################################║
            ╚══════════════════════════════════╝
"""))



def menu():

    choice = input (Colorate.Horizontal(Colors.blue_to_red, "choose: "))
    return choice
def send_email(receiver, sender_email, sender_password, body):
    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = receiver
        msg.attach(MIMEText(body, 'plain'))
        server = smtplib.SMTP('smtp.mail.ru', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver, msg.as_string())
        time.sleep(3)
        server.quit()
        return True
    except Exception as e:
        return False

def main():
    sent_emails = 3
    logo()
    choice = menu()
    if choice == '1':
        print(Colorate.Horizontal(Colors.blue_to_red, "1. cp snos "))
        print(Colorate.Horizontal(Colors.blue_to_red, "2. deanon snop"))
        print(Colorate.Horizontal(Colors.blue_to_red, "4. session snos"))
        print(Colorate.Horizontal(Colors.blue_to_red, "5. prem users snos"))
        print(Colorate.Horizontal(Colors.blue_to_red, "6. virt num snos"))

        comp_choice = input(Colorate.Horizontal(Colors.blue_to_red, "choose: "))

        if comp_choice in ["1", "2", "3", "4", "5", "6"]:

            username = input(Colorate.Horizontal(Colors.blue_to_red, "username: "))
            id = input(Colorate.Horizontal(Colors.blue_to_red, "tg id: "))
            chat_link = input(Colorate.Horizontal(Colors.blue_to_red, "chat link: "))
            violation_link = input(Colorate.Horizontal(Colors.blue_to_red, "violation link: "))
            print(Colorate.Horizontal(Colors.blue_to_red, "wait.."))
            comp_texts = {
                "1": f"Hello, dear telegram support. I found a user on your platform who sells pornographic content with the participation of minors. His username - {username}, his ID - {id}, chat link - {chat_link}, violation link - {violation_link}. I ask you to take action",
                "2": f"Hello, dear telegram support. I found a user on your platform who distributes other people's data without their consent. His username - {username}, his ID - {id}, chat link - {chat_link}, violation link - {violation_link}. Please take action against this user",
                "3": f"Hello, dear telegram support. I found a user on your platform who openly uses profanity and spams in chats. His username - {username}, his ID - {id}, chat link - {chat_link}, violation link - {violation_link}. Please take action against this user",
                "4": f"Hello, dear telegram support. I accidentally clicked on a phishing link and lost access to my account. His username - {username}, his ID - {id}. Please help me recover access",
                "6": f"Good day telegram support! Account {username} , {id} is using a virtual number purchased from a website for number activation. He has no relation to the number, the number does not belong to him. Please look into this matter. Thank you in advance!",
                "5": f"Good day telegram support! Account {username} {id} has purchased premium in your messenger to send spam messages and bypass Telegram restrictions. Please take action!"
            }
            for sent_emails in range(3):
                for sender_email, sender_password in senders.items():
                    comp_text = comp_texts[comp_choice]
                    comp_body = comp_text.format(username=username.strip(), id=id.strip(), chat_link=chat_link.strip(),violation_link=violation_link.strip())
                    send_email(receiver, sender_email, sender_password, comp_body)
                    print(f"sended to {receiver} from {sender_email}!")
                    time.sleep(1)

    elif choice == "2":
        
        print(Colorate.Horizontal(Colors.blue_to_red, "1. deanon"))
        print(Colorate.Horizontal(Colors.blue_to_red, "2. flayer"))
        print(Colorate.Horizontal(Colors.blue_to_red, "3. cp"))
        print(Colorate.Horizontal(Colors.blue_to_red, "4. price channels"))
        ch_choice = input(Colorate.Horizontal(Colors.blue_to_red, "choose: "))

        if ch_choice in ["1", "2", "3", "4"]:
            channel_link = input(Colorate.Horizontal(Colors.blue_to_red, "channel link: "))
            channel_violation = input(Colorate.Horizontal(Colors.blue_to_red, "violation link: "))
            print(Colorate.Horizontal(Colors.blue_to_red, "wait.."))
            comp_texts = {
                "1": f"Hello, dear telegram support. I found a channel on your platform that distributes personal data of innocent people. Channel link - {channel_link}, violation links - {channel_violation}. Please take action.",
                "2": f"Hello, dear telegram support. I found a channel on your platform that distributes cruel treatment of animals. Channel link - {channel_link}, violation links - {channel_violation}. Please take action.",
                "3": f"Hello, dear telegram support. I found a channel on your platform that distributes pornographic content with the participation of minors. Channel link - {channel_link}, violation links - {channel_violation}. Please take action.",
                "4": f"Hello, dear telegram moderator, I want to complain to you about a channel that sells doxxing and swatting services. Channel link:{channel_link} Violation link:{channel_violation} Please take action."
            }

            for sent_emails in range(3):
                for sender_email, sender_password in senders.items():
                    comp_text = comp_texts[ch_choice]
                    comp_body = comp_text.format(channel_link=channel_link.strip(), channel_violation=channel_violation.strip())
                    send_email(receiver, sender_email, sender_password, 'telegram channel report', comp_body)
                    print(f"sended to {receiver} from {sender_email}!")
                    sent_emails += 2
                    time.sleep(5)

        elif choice == "99":
            subprocess.run(['python','main.py'])

if __name__ == "__main__":
    main()
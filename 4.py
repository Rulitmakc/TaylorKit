import whois
from pystyle import Colors, Colorate
import time
import subprocess
import os 

os.system('cls' if os.name == 'nt' else 'clear')

print(Colorate.Vertical(Colors.blue_to_red, """

████████╗░█████╗░██╗░░░██╗██╗░░░░░░█████╗░██████╗░
╚══██╔══╝██╔══██╗╚██╗░██╔╝██║░░░░░██╔══██╗██╔══██╗
░░░██║░░░███████║░╚████╔╝░██║░░░░░██║░░██║██████╔╝
░░░██║░░░██╔══██║░░╚██╔╝░░██║░░░░░██║░░██║██╔══██╗
░░░██║░░░██║░░██║░░░██║░░░███████╗╚█████╔╝██║░░██║
░░░╚═╝░░░╚═╝░░╚═╝░░░╚═╝░░░╚══════╝░╚════╝░╚═╝░░╚═╝


░██████╗███████╗░█████╗░██████╗░░█████╗░██╗░░██╗
██╔════╝██╔════╝██╔══██╗██╔══██╗██╔══██╗██║░░██║
╚█████╗░█████╗░░███████║██████╔╝██║░░╚═╝███████║
░╚═══██╗██╔══╝░░██╔══██║██╔══██╗██║░░██╗██╔══██║
██████╔╝███████╗██║░░██║██║░░██║╚█████╔╝██║░░██║
╚═════╝░╚══════╝╚═╝░░╚═╝╚═╝░░╚═╝░╚════╝░╚═╝░░╚═╝
                        
     ╔══════════════════════════════════════╗
     ║######################################║
     ║  [1]:domain search                   ║
     ║                                      ║
     ║  [99]: exit                          ║
     ║                                      ║
     ║  (install python_whois module)       ║     
     ║######################################║
     ╚══════════════════════════════════════╝
"""))
def main():
    while True:
        choice = input (Colorate.Horizontal(Colors.blue_to_red, "choose: "))
        if choice == "1":
            domen = input (Colorate.Horizontal(Colors.blue_to_red, "entry domain (example.com): "))
            time.sleep(1)
            print(Colorate.Horizontal(Colors.blue_to_green, "searching.."))
            time.sleep(1)
            domain_info = whois.whois(domen)
            print(domain_info)

        elif choice == "99":
            print(Colors.red, "exit..")
            time.sleep(2)
            subprocess.run(['python','main.py'])

        else:
            print(Colorate.Horizontal(Colors.red, "\nInvalid choice !"))
            time.sleep(2)

if __name__ == "__main__":
    main()
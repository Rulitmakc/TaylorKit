from pystyle import Colorate, Colors, Center
import os
from phonenumbers import geocoder, carrier, timezone
import subprocess


os.system('cls' if os.name == 'nt' else 'clear')

def search_databases(query):
    found = False
    db_files = ["databases/BD.csv", "databases/BD1.csv", "databases/BD2.csv", "databases/BD3.csv", "databases/BD4.csv", "databases/BD5.csv", "databases/BD6.csv", "databases/BD7.csv", "databases/BD8.csv", "databases/BD9.csv", "databases/BD10.csv", "databases/BD11.csv", "databases/BD12.csv", "databases/BD13.csv", "databases/BD14.csv", "databases/BD15.csv" ,"databases/BD16.csv", "databases/BD17.csv", "databases/BD18.csv", "databases/BD19.csv"]

    print(Colorate.Horizontal(Colors.blue_to_green, f"\n[#] finding"))

    for db_file in db_files:
        try:
            if not os.path.exists(db_file):
                print(Colorate.Horizontal(Colors.red_to_yellow, f"\n[!] db not found: {db_file}"))
                continue
                
            with open(db_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                db_found = False
                
                for line in lines:
                    line = line.strip()
                    if not line:
                        continue
                        
                    if query.lower() in line.lower():
                        if not db_found:
                            print(Colorate.Horizontal(Colors.blue_to_green, f"\n[+] found:"))
                            db_found = True
                            
                        parts = line.split(',')
                        for part in parts:
                            part = part.strip('" ')
                            if part:
                                print(Colorate.Horizontal(Colors.blue_to_red, f"-> {part}"))
                        found = True
                        
        except Exception as e:
            print(Colorate.Horizontal(Colors.red_to_yellow, f"\n[!] reading db file error {db_file}: {str(e)}"))

    if not found:
        print(Colorate.Horizontal(Colors.red_to_yellow, "\n[-] no matches"))

def main():
    
    while True:
        print(Center.XCenter(Colorate.Vertical(Colors.blue_to_red, '''


████████╗░█████╗░██╗░░░██╗██╗░░░░░░█████╗░██████╗░
╚══██╔══╝██╔══██╗╚██╗░██╔╝██║░░░░░██╔══██╗██╔══██╗
░░░██║░░░███████║░╚████╔╝░██║░░░░░██║░░██║██████╔╝
░░░██║░░░██╔══██║░░╚██╔╝░░██║░░░░░██║░░██║██╔══██╗
░░░██║░░░██║░░██║░░░██║░░░███████╗╚█████╔╝██║░░██
░░░╚═╝░░░╚═╝░░╚═╝░░░╚═╝░░░╚══════╝░╚════╝░╚═╝░░╚═╝

    ░██████╗░█████╗░███████╗████████╗
    ██╔════╝██╔══██╗██╔════╝╚══██╔══╝
    ╚█████╗░██║░░██║█████╗░░░░░██║░░░
    ░╚═══██╗██║░░██║██╔══╝░░░░░██║░░░
    ██████╔╝╚█████╔╝██║░░░░░░░░██║░░░
    ╚═════╝░░╚════╝░╚═╝░░░░░░░░╚═╝░░░
    ╔══════════════════════════════════╗
    ║##################################║
    ║ [1]:SEARCH DB                    ║ 
    ║                                  ║
    ║ [99]:EXIT                        ║
    ║##################################║
    ╚══════════════════════════════════╝
''')))

        choice = input(Colorate.Horizontal(Colors.blue_to_red, "\n[#] choose: "))
        
        if choice == "1":
            
            query = input(Colorate.Horizontal(Colors.blue_to_green, "\n[#] entry query "))
            
            search_databases(query)
            input(Colorate.Horizontal(Colors.blue_to_red, "\n[#] enter to contnue"))
            
        elif choice == "99":
            print(Colorate.Horizontal(Colors.blue_to_red,"\n exit..."))
            subprocess.run(['python','main.py'])
            
        else:
            print(Colorate.Horizontal(Colors.red_to_yellow, "\n[!] Invalid choice"))
            continue

if __name__ == "__main__":
    main()
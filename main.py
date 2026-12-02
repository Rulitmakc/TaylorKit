
import subprocess
import os
import asyncio
import aiohttp
import socket
import random
import time
import requests
from bs4 import BeautifulSoup
from pystyle import *
from ipwhois import IPWhois
from telebot import types
import csv
import json
from phonenumbers import geocoder, carrier, timezone
from ctypes import wintypes
import phonenumbers
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from termcolor import colored
from pystyle import Colorate, Colors, Center
import webbrowser
import urllib.parse
import platform
import aiofiles
import fake_useragent
import whois 
import colorama


def lookup_phone(phone):
    try:
        parsed_number = phonenumbers.parse(phone)
        location = geocoder.description_for_number(parsed_number, "ru")
        operator = carrier.name_for_number(parsed_number, "ru")
        time_zones = timezone.time_zones_for_number(parsed_number)
        
        print(Colorate.Horizontal(Colors.blue_to_red, "\n number info"))
        print(Colorate.Horizontal(Colors.blue_to_red, f" country: {location}"))
        print(Colorate.Horizontal(Colors.blue_to_red, f" operator: {operator}"))
        
        filtered_zones = []
        if location == "Russia":
            filtered_zones = [tz for tz in time_zones if "Asia" in tz or "Europe" in tz]
            filtered_zones.sort()
        else:
            filtered_zones = time_zones
            
        try:
            response = requests.get(f"https://nominatim.openstreetmap.org/search?country={location}&format=json")
            if response.status_code == 200:
                data = response.json()
                if data:
                    lat = data[0]['lat']
                    lon = data[0]['lon']
                    print(Colorate.Horizontal(Colors.blue_to_red, f"coordinates {lat}, {lon}"))
        except:
            pass
        
        print(Colorate.Horizontal(Colors.blue_to_red, "\n Possible links to social networks:"))
        print(Colorate.Horizontal(Colors.blue_to_red, f" WhatsApp: https://wa.me/{phone.replace('+', '')}"))
        print(Colorate.Horizontal(Colors.blue_to_red, f" Telegram: https://t.me/+{phone.replace('+', '')}"))
        print(Colorate.Horizontal(Colors.blue_to_red, f" Viber: viber://chat?number={phone.replace('+', '')}"))
            
    except Exception as e:
        print(Colorate.Horizontal(Colors.red_to_yellow, f"\n Error searching for information: {str(e)}"))
        print(Colorate.Horizontal(Colors.red_to_yellow, " Please check the phone number format"))


def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

Intro = """

████████╗░█████╗░██╗░░░██╗██╗░░░░░░█████╗░██████╗░  
╚══██╔══╝██╔══██╗╚██╗░██╔╝██║░░░░░██╔══██╗██╔══██╗  
░░░██║░░░███████║░╚████╔╝░██║░░░░░██║░░██║██████╔╝  
░░░██║░░░██╔══██║░░╚██╔╝░░██║░░░░░██║░░██║██╔══██╗  
░░░██║░░░██║░░██║░░░██║░░░███████╗╚█████╔╝██║░░██║  
░░░╚═╝░░░╚═╝░░╚═╝░░░╚═╝░░░╚══════╝░╚════╝░╚═╝░░╚═╝  

██╗░░██╗██╗████████╗
██║░██╔╝██║╚══██╔══╝
█████═╝░██║░░░██║░░░
██╔═██╗░██║░░░██║░░░
██║░╚██╗██║░░░██║░░░
╚═╝░░╚═╝╚═╝░░░╚═╝░░░                                                                    

                
Welcome to Taylor kit! Press "Enter" to continue.
"""

Anime.Fade(Center.Center(Intro), Colors.blue_to_red,Colorate.Vertical, interval=0.060, enter=True)

def show_banner():
    banner = """
    
            ████████╗░█████╗░██╗░░░██╗██╗░░░░░░█████╗░██████╗░  
            ╚══██╔══╝██╔══██╗╚██╗░██╔╝██║░░░░░██╔══██╗██╔══██╗  
            ░░░██║░░░███████║░╚████╔╝░██║░░░░░██║░░██║██████╔╝  
            ░░░██║░░░██╔══██║░░╚██╔╝░░██║░░░░░██║░░██║██╔══██╗  
            ░░░██║░░░██║░░██║░░░██║░░░███████╗╚█████╔╝██║░░██║  
            ░░░╚═╝░░░╚═╝░░╚═╝░░░╚═╝░░░╚══════╝░╚════╝░╚═╝░░╚═╝  

                        ██╗░░██╗██╗████████╗
                        ██║░██╔╝██║╚══██╔══╝
                        █████═╝░██║░░░██║░░░
                        ██╔═██╗░██║░░░██║░░░
                        ██║░╚██╗██║░░░██║░░░
                        ╚═╝░░╚═╝╚═╝░░░╚═╝░░░

    ╔═══════════════════════════════════════════════════════════════════════╗
    ║#######################################################################║
    ║                                                                       ║
    ║           [1]:DoS                      [2]:DB search                  ║
    ║                                                                       ║
    ║        [3]:codes flood                 [4]:domain search              ║
    ║                                                                       ║
    ║        [5]:info                        [6]:snoser                     ║
    ║                                                                       ║
    ║           [7]: leaks                   [8]:spam on email              ║
    ║                                                                       ║
    ║                           [99]:exit                                   ║
    ║                                                                       ║
    ╚═══════════════════════════════════════════════════════════════════════╝
    """
    print(Colorate.Vertical(Colors.blue_to_red, banner))

def main_menu():
    while True:
        clear_console()
        show_banner()

        choice = input(Colorate.Horizontal(Colors.red_to_blue, "\nchoose: "))

        if choice == "1":
            subprocess.run(['python','1.py'])

        elif choice == "2":
            subprocess.run(['python','2.py'])

        elif choice == "3":
            subprocess.run(['python','3.py'])

        elif choice == "4":
            subprocess.run(['python','4.py'])

        elif choice == "5":
            print(Colorate.Horizontal(Colors.blue_to_red, """
╭────────────────────────╮
(    PHONE LOOKUP        )
╰────────────────────────╯"""))
            
            phone = input(Colorate.Horizontal(Colors.blue_to_green, "\n[#] Enter phone number:"))
            lookup_phone(phone)
            input(Colorate.Horizontal(Colors.blue_to_green, "\n[#] Press enter to continue"))

        elif choice == "6":
            subprocess.run(['python','6.py'])

        elif choice == "7":
            subprocess.run(['python','7.py'])
        
        elif choice == "8":
            subprocess.run(['python','12.py'])

        elif choice == "99":
            subprocess.run(['python','99.py'])
            break

        else:
            print(Colorate.Horizontal(Colors.red, "\nInvalid choice"))
            time.sleep(2)

if __name__ == "__main__":
    main_menu()
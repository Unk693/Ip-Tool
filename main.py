import os
os.system("pip install requests colorama")
import requests
from colorama import Fore, init
init()
title = """
  _  ___      _____         _ 
 | |/ / |___ |_   _|__  ___| |
 | ' <| (_-<   | |/ _ \/ _ \ |
 |_|\_\_/__/   |_|\___/\___/_|
                              
 1. Rastrear una IP
 2. Obtener mi IP
 3. Pingear una IP
 4. Salir
"""
import requests

ip = requests.get('https://api.ipify.org').text
while True:
    print(Fore.RED + title)
    option = input(Fote.RED + "Option?: " + Fore.YELLOW)
    if option == "1":
        ipp = input(Fore.RED + "Escribe una IP para rastrear: " + Fore.CYAN)
        url = f"https://ipinfo.io/{ipp}/json"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            print(Fore.RED + "IP.     : {ipp}")
            print(Fore.RED + "Pais.   : {data.get('country')}")
            print(Fore.RED + "Ciudad. : {data.get('city')}")
            print(Fore.RED + "Latitud : {data.get('lat')}")
            print(Fore.RED + "Longitud: {data.get('lon'))}")
            print(Fore.RED + "Hostname: {data.get('hostname')}")
    elif option == "2":
        print(Fore.RED + f"Tu IP es: {ip}")
        input(Fore.RED + "Enter Para Cerrar El Programa. . .")
    elif option == "3":
        op = input(Fore.RED + "Escribe una IP: " + Fore.CYAN)
        os.system(f"ping {op}")
        input(Fore.RED + "Enter Para Salir Del Programa. . .")
    elif option == "4":
        os.system("exit")

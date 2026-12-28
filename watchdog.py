import os # detect operating system
import subprocess # run terminal commands
import socket # DNS lookup
from datetime import datetime # current time

# get curret time
Initial_time = datetime.now()

print("Network watchdog Initiated....",Initial_time)

# open a file named watchdog_log.txt to store logs
log_file = open("watchdog_log.txt","w")

# writing in log file..
log_file.write("Network Watchdog Initiated...." + str(Initial_time) + "\n\n")

# Detection of OS(Operating System) and accordingly choose ping flag
if os.name == "nt":
    flag = "-n" # windows
else:
    flag = "-c" # linux/mac

# OS            |       os.name value
#---------------|--------------------
# Window        |          nt
#---------------|--------------------
# Linux/mac     |         posix

print("[*] Pinging google.com...")

# Run ping command 
command = ["ping", flag , "5" , "google.com"]

result = subprocess.run(command , capture_output = True , text = True) # capture_output = True --> output is saved

ping_output = result.stdout

print(ping_output)

# saving of ping output in log file..

log_file.write("==== PING OUTPUT =====\n")
log_file.write(ping_output + "\n")

# Resolving nitrkl.ac.in
print("Resolving nitrkl.ac.in...")
ip_address = socket.gethostbyname("nitrkl.ac.in")
print("Resolved IP:" , ip_address)

# saving of resolved address in log file...

log_file.write("====DNS RESOLUTION====\n") # DNS(Domain Name System) resolution --> conversion of domain name into it's IP address.

log_file.write("nitrkl.ac.in -->" + ip_address + "\n")

log_file.close()

print("Complete...Log saved to watchdog_log.txt")



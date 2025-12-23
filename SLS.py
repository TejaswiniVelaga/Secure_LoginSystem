import hashlib
import re
from datetime import datetime
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
def is_strong_password(password):
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    if not re.search(r"[!@#$%^&*()_+]", password):
        return False
    return True
def signup():
    username = input("Enter username: ")
    password = input("Enter password: ")
    if not is_strong_password(password):
        print("Weak password. Use uppercase, lowercase, digit, special char.")
        return
    hashed = hash_password(password)
    with open("users.txt", "a") as f:
        f.write(f"{username}|{hashed}|0|False\n")
def login():
    username = input("Username: ")
    password = input("Password: ")

    with open("users.txt", "r") as f:
        users = f.readlines()

    user_found = False

    for i in range(len(users)):
        u, p, fails, locked = users[i].strip().split("|")

        if u == username:
            user_found = True

            if locked == "True":
                print("Account locked due to multiple failed attempts.")
                log_event(username, "LOGIN_BLOCKED")
                return

            if hash_password(password) == p:
                print("Login successful.")
                users[i] = f"{u}|{p}|0|False\n"
                log_event(username, "LOGIN_SUCCESS")
            else:
                fails = int(fails) + 1
                if fails >= 3:
                    print("Account locked due to brute-force attempts.")
                    users[i] = f"{u}|{p}|{fails}|True\n"
                    log_event(username, "ACCOUNT_LOCKED")
                else:
                    print("Incorrect password.")
                    users[i] = f"{u}|{p}|{fails}|False\n"
                    log_event(username, "FAILED_LOGIN")

            break

    if not user_found:
        print("User not found.")

    with open("users.txt", "w") as f:
        f.writelines(users)

def log_event(username, event):
    with open("logs.txt", "a") as log:
        log.write(f"{datetime.now()} | {username} | {event}\n")
def main():
    while True:
        print("\n1. Signup\n2. Login\n3. Exit")
        choice = input("Choose: ")
        if choice == "1":
            signup()
        elif choice == "2":
            login()
        elif choice == "3":
            break
if __name__ == "__main__":
    main()

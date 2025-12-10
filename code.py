import json
import os

DATA_FILE = 'users.json'

def load_users():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    return {}

def save_users(users):
    with open(DATA_FILE, 'w') as file:
        json.dump(users, file, indent=4)

def register(username, password):
    users = load_users()
    if username in users:
        return "Username already exists."
    users[username] = password
    save_users(users)
    return "Registration successful."

def login(username, password):
    users = load_users()
    if username not in users:
        return "Username not found."
    if users[username] != password:
        return "Incorrect password."
    return "Login successful."

def main():
    while True:
        choice = input("Do you want to (1) Register or (2) Login? (q to quit): ")
        if choice == '1':
            username = input("Enter username: ")
            password = input("Enter password: ")
            print(register(username, password))
        elif choice == '2':
            username = input("Enter username: ")
            password = input("Enter password: ")
            print(login(username, password))
            break
        elif choice.lower() == 'q':
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

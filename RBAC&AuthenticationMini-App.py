users = {
    "user1": {
        "role": "admin",
        "password": "admin1234"
    },
    "user2": {
        "role": "user",
        "password": "user1234"
    }
}

currentUser = "user1"
taskList = []

def add_task(task):
    if users[currentUser]["role"] == "admin":
        taskList.append(task)
        print("Added to task list.")
    else:
        print("You do not have permission to edit the task list.")

def request_task(task):
    if users[currentUser]["role"] == "user":
        print("Task request submitted.")
    else:
        print("Task requests are for users only.")


def main():
    global currentUser
    currentUser = input("Enter username: ")
    password = input("Enter password: ")

    if currentUser not in users:
        print("Unable to login")
        return
    if password != users[currentUser]["password"]:
        print("Incorrect password. Unable to login.")
        return
    print(f"Logged in as: {currentUser}")
    print("Admin can add tasks by pressing 1, users can request tasks by pressing 2.")
    choice = input()
    if choice != "1" and choice != "2":
        print("Invalid choice")
        return
    if choice == "1":
        task = input("What task would you like to add? ")
        add_task(task)
    else:
        task = input("What task would you like to request? ")
        request_task(task)
    
if __name__ == "__main__":
    main()

# This program is protected by user profiles and passwords. If the username entered is not in the dictionary, you cannot progress. Additionally, if the password for the username is incorrect, access is denied. With both of these safeguards in place, this program primarily demonstrates the confidentiality aspect of the CIA triad (excluding password hashing per assignment instructions).
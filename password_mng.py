import random 
import string 


passwords = {}

try :
    with open("password.txt", 'r') as passwordfile:

        for line in passwordfile:
            website, pwd = line.strip().split(":")

            passwords[website] = pwd

except:
    pass

def password_generate():
    char = string.ascii_letters + "!@#$%^&*()_+:" + string.digits
    password = "".join(random.choice(char) for _ in range(12))
    return password

count = 0

while True:
    print("------ Management password file -------")
    print("1. Add new password")
    print("2. Show all password")
    print("3. Exit")

    try :
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if choice == 1:
        website = input("Enter the website name: ")
        password = password_generate()
        passwords[website] = password

        with open("password.txt", 'a') as passwordfile:
            passwordfile.write(f"{website}:{password}\n")

        print(f"Password for {website} has been generated and saved.")

    elif choice == 2:
        if not passwords:
            print("No passwords stored.")
        else:
            print("Stored passwords for all websites:")
            for website, pwd in passwords.items():
                print(f"{website}: {pwd}")

    elif choice == 3:
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please try again.")
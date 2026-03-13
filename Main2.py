username = "admin"
password = "python"

attempts = 3

while attempts > 0:
    user = input("Enter username: ")
    pw = input("Enter your password")

    if user == username and pw == password:
        print("Login successfull")
        break
    else:
        attempts = attempts - 1
        print("Incorrect credentials")
        print("Attempts left: ",attempts)

if attempts == 0:
    print("Account locked")
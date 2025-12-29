try:
    username = input("username: ")
    password = input("password: ")

    if password != "admin123":
        raise ValueError("Incorrect password")

        print("login sucessful")
except ValueError as e:
        print(e)
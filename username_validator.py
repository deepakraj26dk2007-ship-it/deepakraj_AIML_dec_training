username = input("Enter a username: ")

if username.strip() == "":
    print("Invalid: username cannot contain only spaces.")
elif len(username) < 5:
    print("Invalid: username must be at least 5 characters long.")
elif username.strip().lower() == "admin":
    print("Invalid: 'admin' is a reserved username.")
else:
    print("Valid username.")

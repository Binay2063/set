database = {"ram": "1234", "sita": "abcd"}

input_user = input("Enter username: ")
password = input("Enter password: ")

if input_user in database and database[input_user] == password:
    print("Login Successful")
else:
    print("Login Failed")
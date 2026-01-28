users = {}

while True:
  username = input("Enter name: ")
  email = input("Enter email: ")
  password = input("Enter password: ")
  
  users[username] = {'email': email, 'password': password}
  print(users)

  # loop for easy readability
  for key, value in users.items():
    print(key, ":", value)
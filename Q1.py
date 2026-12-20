username = input("Enter username: ")
username = username.strip()
if len(username)<5:
  print("Invalid username: minimum 5 characters required")
elif username =="":
  print("Invalid username: username cannot be empty")
elif username.lower()=="admin":
  print("Invalid username : Admin is not allowed")
else:
  print("Valid username")

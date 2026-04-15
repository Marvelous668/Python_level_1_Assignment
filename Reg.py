First_name = input("Enter your First name: ")
Last_name = input ("Enter your last name: ")

while True:
    email = input("Enter your Email: ").lower()
    if email.endswith("@gmail.com") or email.endswith("yahoo.com"):
       break
    else:
        print("invalid email")
        continue
while True:
    password = input("Enter Password: ")
    confirm_password = input("confirm your  password: ")
    if password != confirm_password:
        print("Different password detected. Input the same password")
        continue
    elif len(password) <= 8 :
        print("Use Strong Password. Password character must be 8 in length")
        continue
    else:
        print("REGISTRATION SUCCESSFUL")
        print(f"Welcome {First_name} {Last_name}")
        break

    
    
      
        
            




   
 
      
    
    
  
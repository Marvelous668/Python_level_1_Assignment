user_info = {
    
             "email_add" : "marvelous@gmail.com",
             "password" : "olamiposi12?",
             "name" : "Adekunle Marvelous"
}

count = 0
while True:
    if count >= 5:
        print("you have exceed your limit. Try again in the next 3 minutes")
    email = input("Enter your email: ").lower()
    passkey = input("Enter your passworrd: ")
    count += 1
    if email != user_info["email_add"] :
        print("invalid email")
    elif passkey != user_info["password"] :
        print("incorrect password") 
        continue  
    else:
        print("you are successfully login")
        print("Welcome",user_info["name"])
        break

        



         
    

    


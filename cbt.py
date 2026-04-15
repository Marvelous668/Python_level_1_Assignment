user_info = []

while True:
    print("Register , Login , Exit")
    select_option = input("Select option (Register, Login, Exit): ").strip().lower()
    if select_option == "register":
        first_name = input("Enter your first name: ").strip().lower()
        last_name = input("Enter your last name: ").strip().lower()
        username = input("Enter your username: ")

        email = input("Enter your email: ").strip().lower()
        while not email.endswith("@gmail.com") or email.endswith("@yahoo.com"):
            print("Invalid email")
            email = input("Enter your email: ").strip().lower()

        password = input("Enter your password: ")
        confirm_password = input("Confirm password: ")
        while password != confirm_password:
            print("Passwords do not match")
            password = input("Enter your password: ")
            confirm_password = input("Confirm password: ")
        print("Registration Successful")
        user_info.append([first_name, last_name, username, email, password])
        start_test = input("Do you want to take your test now (Yes or No): ").strip().lower()
        if start_test == "yes":
            print("Proceed to login")
        elif start_test == "no":
            print("Returning to main menu.")
        else:
            print("Invalid input. Returning to main menu.")
        continue
    elif select_option == "login":
        your_email = input("Enter your email: ").strip().lower()
        your_password = input("Enter your password: ")
        found = False
        for user in user_info:
            if your_email == user[3]:
                found = True
                if your_password == user[4]:
                    print("Login successful")
                    question_bank = (
                        ("1. Who is the CEO of Google", "A. Steve Job B. Larry Page C. Sundar Pichai D. Tim Cook", "C"),
                        ("2. Which company uses the slogan 'Think Different'", "A. Microsoft B. Apple C. Google D. Amazon", "B"),
                        ("3. Which of these is NOT a programming language", "A. Python B. Java C. HTML D. C++", "C"),
                        ("4. Which of these is NOT a web browser", "A. Chrome B. Firefox C. Opera D. Microsoft Word", "D"),
                        ("5. Which of these is NOT a social media platform", "A. Facebook B. Twitter C. Instagram D. Netflix", "D")
                    )
                    score = 0
                    for question, options, correct_answer in question_bank:
                        print(f"{question}")
                        print(options)
                        answer = input("Enter your answer (A, B, C, D): ").strip().upper()
                        if answer == correct_answer:
                            print("Correct")
                            score += 1
                        else:
                            print(f"Wrong The correct answer was {correct_answer}")
                    print(f"Your score is {score} out of {len(question_bank)}")
                    break  
                else:
                    print("Incorrect password")
                    break
        if not found:
            print("Invalid email")
        continue  
    elif select_option == "exit":
        break
    else:
        print("Error. Choose from the options (Register, Login, Exit)")
        continue
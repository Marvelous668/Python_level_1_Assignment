user_info = {} 


question_bank = {
    1: {
        "question": "Who is the CEO of Google?",
        "options": {
            "A": "Steve Jobs",
            "B": "Larry Page",
            "C": "Sundar Pichai",
            "D": "Tim Cook"
        },
        "answer": "C"
    },
    2: {
        "question": "Which company uses the slogan 'Think Different'?",
        "options": {
            "A": "Microsoft",
            "B": "Apple",
            "C": "Google",
            "D": "Amazon"
        },
        "answer": "B"
    },
    3: {
        "question": "Which of these is NOT a programming language?",
        "options": {
            "A": "Python",
            "B": "Java",
            "C": "HTML",
            "D": "C++"
        },
        "answer": "C"
    },
    4: {
        "question": "Which of these is NOT a web browser?",
        "options": {
            "A": "Chrome",
            "B": "Firefox",
            "C": "Opera",
            "D": "Microsoft Word"
        },
        "answer": "D"
    },
    5: {
        "question": "Which of these is NOT a social media platform?",
        "options": {
            "A": "Facebook",
            "B": "Twitter",
            "C": "Instagram",
            "D": "Netflix"
        },
        "answer": "D"
    }
}

while True:
    print("\nOptions: Register, Login, Exit")
    select_option = input("Select option (Register, Login, Exit): ").strip().lower()

    if select_option == "register":
        first_name = input("Enter your first name: ").strip().title()
        last_name = input("Enter your last name: ").strip().title()
        username = input("Enter your username: ").strip()


        email = input("Enter your email: ").strip().lower()
        while not (email.endswith("@gmail.com") or email.endswith("@yahoo.com")):
            print("Invalid email. Must end with @gmail.com or @yahoo.com")
            email = input("Enter your email: ").strip().lower()

    
        if email in user_info:
            print("Email already registered. Please login instead.")
            continue


        password = input("Enter your password: ")
        confirm_password = input("Confirm password: ")
        while password != confirm_password:
            print("Passwords do not match")
            password = input("Enter your password: ")
            confirm_password = input("Confirm password: ")

        print(" Registration Successful")

        user_info[email] = {
            "first_name": first_name,
            "last_name": last_name,
            "username": username,
            "password": password
        }

        start_test = input("Do you want to take your test now (Yes or No): ").strip().lower()
        if start_test == "yes":
            print("Proceed to login")
        elif start_test == "no":
            print("Returning to main menu.")
        else:
            print("Invalid input. Returning to main menu.")

    elif select_option == "login":
        your_email = input("Enter your email: ").strip().lower()
        your_password = input("Enter your password: ").strip()

        if your_email in user_info:
            if your_password == user_info[your_email]["password"]:
                print(f" Login successful. Welcome {user_info[your_email]['first_name']}!")

                score = 0
                for q_num, q_data in question_bank.items():
                    print(f"\n{q_num}. {q_data['question']}")
                    for option, text in q_data["options"].items():
                        print(f"{option}. {text}")
                    answer = input("Enter your answer (A, B, C, D): ").strip().upper()
                    if answer == q_data["answer"]:
                        print(" Correct")
                        score += 1
                    else:
                        print(f" Wrong. The correct answer was {q_data['answer']}")

                print(f"\nYour score is {score} out of {len(question_bank)}")

            else:
                print(" Incorrect password")
        else:
            print(" Invalid email. Please register first.")

    elif select_option == "exit":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Error. Choose from the options (Register, Login, Exit)")

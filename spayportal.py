students_info = {}
current_student = None  


def reg_portal():
    name = input("Enter your name: ").strip().title()

    while True:
        email = input("Enter your email: ").strip().lower()
        if email.endswith("@gmail.com") or email.endswith("@yahoo.com"):
            if email not in students_info:
                break
            else:
                print("Email already registered ")
        else:
            print("Email must end with @gmail.com or @yahoo.com")

    while True:
        password = input("Create password: ").strip()
        confirm_password = input("Confirm password: ").strip()
        if password == confirm_password:
            break
        else:
            print("Passwords do not match!")

    while True:
        amount = input("How much do you want to put in your account: ").strip()
        if amount.isdecimal():
            amount = float(amount)
            if amount >= 1000:
                students_info[email] = {"name": name, "password": password, "balance": amount}
                print("\nRegistration successful ")
                return
            else:
                print("The least amount to put in your account is #1000")
        else:
            print("Enter a valid amount (e.g., 1000)")


def log_portal():
    global current_student
    email = input("Enter your email: ").strip().lower()
    password = input("Enter your password: ").strip()

    if email in students_info and students_info[email]["password"] == password:
        current_student = email
        print(f"Login successful . Welcome {students_info[email]['name']}!")
        home_page()
    else:
        print("Invalid email or password ")


def make_payment():
    global current_student
    student = students_info[current_student]

    while True:
        pay_amount = input("How much do you want to pay: ").strip()
        if pay_amount.isdecimal():
            pay_amount = float(pay_amount)
            if pay_amount > 0:
                if pay_amount <= student["balance"]:
                    student["balance"] -= pay_amount
                    print(f"Payment of #{pay_amount} successful ")
                    print(f"Remaining balance: #{round(student['balance'], 2)}")
                    return
                else:
                    print(f"Insufficient balance. Your balance is #{student['balance']}")
            else:
                print("Invalid amount (must be greater than 0)")
        else:
            print("Error: input digits only")


def check_balance():
    global current_student
    student = students_info[current_student]
    print(f"\nYour balance is #{round(student['balance'], 2)}\n")


def home_page():
    global current_student
    student = students_info[current_student]

    while True:
        print(f"\nWelcome {student['name']}!\n")
        print("""
        1. Make Payment
        2. Check Balance
        0. Logout
        """)
        options = input("Select option (0-2): ").strip()
        if options == "1":
            make_payment()
        elif options == "2":
            check_balance()
        elif options == "0":
            print("Logging out...")
            current_student = None
            break
        else:
            print("Invalid option. Select from (0-2)")


def portal():
    while True:
        print("""
        ====== Student Payment Portal ======
        1. Login
        2. Register
        0. Exit
        """)
        options = input("Select option (0-2): ").strip()
        if options == "1":
            log_portal()
        elif options == "2":
            reg_portal()
        elif options == "0":
            print("Goodbye ")
            break
        else:
            print("Invalid option. Select from (0-2)")


portal()

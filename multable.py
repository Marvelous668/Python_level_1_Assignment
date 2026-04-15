while True:
    start = int(input("Enter start table: "))
    stop = int(input("enter the stop table: "))
    for i in range(start, stop + 1):
        print(f"Multiplication table of {i}")
        for j in range(1, 12 + 1):
            print(f"{i} x {j} = {i * j}")
    option = input("continue or stop: ").lower()    
    if option == "stop":
        break




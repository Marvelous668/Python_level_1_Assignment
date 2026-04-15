set_list = []
def create_set():
    
    
    while True:
        count = 0
        set_num = input("Enter the number of set: ")
        if set_num.isdecimal():
            set_num = int(set_num)
            if set_num >= 2 :
                for i in range(1, set_num + 1):
                    count +=1
                    set_container = input(f"create set{i} (comma separated e.g 1,2):  ").strip().removesuffix(",")
                    clean_set =  set(each_element.strip() for each_element in set_container.split(","))
                    set_list.append(clean_set)
                print("\n sets created successfully")   
                for serial_num, clean_set in enumerate(set_list, start=1) :
                    print(f"set {serial_num} : {clean_set}")
                set_operation()
                break
                    
            else:
                print("set number must be greater than 1")
        else:
            print("Set number must be a Digit")




def choose_sets():
    """Let the user pick which sets to operate on"""
    print("\nAvailable sets:")
    for idx, s in enumerate(set_list, start=1):
        print(f"{idx}. {s}")

    choices = input("Enter the set numbers you want (comma separated, e.g. 1,3): ")
    indices = [int(x.strip()) - 1 for x in choices.split(",")]
    
    # return only the chosen sets
    return [set_list[i] for i in indices]


def set_operation():
    while True:
        print("\nSet operations")
        print("""  
                1. Union
                2. Intersection
                3. Difference (First chosen - others)
                4. Symmetric Difference
                5. Subset check
                6. Superset check
                7. Disjoint check
                0. Exit
        """)
        option = input("Select option (0-7): ")

        if option == "0":
            print("Exiting calculator...")
            break

        # Let user choose sets
        chosen = choose_sets()

        if len(chosen) < 2:
            print(" You must choose at least 2 sets!")
            continue

        if option == "1":  # Union
            result = set.union(*chosen)
            print("Union =", result)

        elif option == "2":  # Intersection
            result = set.intersection(*chosen)
            print("Intersection =", result)

        elif option == "3":  # Difference
            result = chosen[0].copy()
            for s in chosen[1:]:
                result -= s
            print("Difference =", result)

        elif option == "4":  # Symmetric difference
            result = chosen[0].copy()
            for s in chosen[1:]:
                result ^= s
            print("Symmetric Difference =", result)

        elif option == "5":  # Subset
            for i in range(len(chosen)):
                for j in range(i+1, len(chosen)):
                    print(f"Set{i+1} ⊆ Set{j+1}? {chosen[i].issubset(chosen[j])}")

        elif option == "6":  # Superset
            for i in range(len(chosen)):
                for j in range(i+1, len(chosen)):
                    print(f"Set{i+1} ⊇ Set{j+1}? {chosen[i].issuperset(chosen[j])}")

        elif option == "7":  # Disjoint
            for i in range(len(chosen)):
                for j in range(i+1, len(chosen)):
                    print(f"Set{i+1} ∩ Set{j+1} = ∅ ? {chosen[i].isdisjoint(chosen[j])}")

        else:
            print(" Invalid option, try again.")
            
create_set()        

        
    
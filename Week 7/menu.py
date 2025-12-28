def display_menu():
    print("\n--- Menu ---")
    print("1) Input numbers")
    print("2) Ordered numbers")
    print("3) Minimum of the numbers")
    print("4) Maximum of the numbers")
    print("5) Average of the numbers")
    print("0) End")
    print("------------")

store_data = []

display_menu()
query = input("Enter your choice (0-5):\n")

while query != "0":
    if query == "1":
        user_data = input("Enter numbers separated by blanks:\n")
        parts = user_data.split()
        store_data = []
        for x in parts:
            store_data.append(int(x))
        print("Successfully stored", len(store_data), "numbers.")

    elif query == "2":
        if len(store_data) == 0:
            print("No numbers stored yet.")
        else:
            ordered = sorted(store_data)
            print("Numbers in ascending order:", end=" ")
            for n in ordered:
                print(n, end=" ")
            print()

    elif query == "3":
        if len(store_data) == 0:
            print("No numbers stored yet.")
        else:
            minimum = store_data[0]
            for n in store_data:
                if n < minimum:
                    minimum = n
            print("The minimum number is:", minimum)

    elif query == "4":
        if len(store_data) == 0:
            print("No numbers stored yet.")
        else:
            maximum = store_data[0]
            for n in store_data:
                if n > maximum:
                    maximum = n
            print("The maximum number is:", maximum)

    elif query == "5":
        if len(store_data) == 0:
            print("No numbers stored yet.")
        else:
            total = 0
            for n in store_data:
                total += n
            average = total / len(store_data)
            print("The average of the numbers is:", round(average, 2))

    else:
        print("Invalid choice. Please select 0-5.")

    display_menu()
    query = input("Enter your choice (0-5):\n")

print("Exiting the program. Goodbye!")

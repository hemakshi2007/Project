print("=====================================================")
print("             MOVIE TICKET BOOKING SYSTEM             ")
print("=====================================================\n")

print("Available Movies:\n")
print("1. Avengers        - Tickets Left: 50  - Price: ₹250")
print("2. Inception       - Tickets Left: 30  - Price: ₹200")
print("3. Interstellar    - Tickets Left: 25  - Price: ₹300")

print("\n=====================================================\n")
print("                   SCREEN THIS SIDE")
print("                   ----------------\n")
print("                        [1] [2] [3] [4] [5]")
print("                        [6] [7] [8] [9] [10]")
print("                        [11] [12] [13] [14] [15]")
print("                        [16] [17] [18] [19] [20]")
print("                        [21] [22] [23] [24] [25]")
print("\n=====================================================\n")

choice = input("Enter movie name: ")
tickets = int(input("Enter number of tickets: "))

if choice.lower() == "avengers":
    price = 250
    left = 50 - tickets
elif choice.lower() == "inception":
    price = 200
    left = 30 - tickets
elif choice.lower() == "interstellar":
    price = 300
    left = 25 - tickets
else:
    print("\nMovie not found.")
    exit()

if tickets > 0 and left >= 0:
    total = tickets * price
    print("\n=====================================================")
    print("                 BOOKING SUCCESSFUL                  ")
    print("=====================================================")
    print(f"Movie Name       : {choice}")
    print(f"Tickets Booked   : {tickets}")
    print(f"Ticket Price     : ₹{price}")
    print(f"Total Amount     : ₹{total}")
    print(f"Tickets Left     : {left}")
    print("=====================================================")
    print("           Enjoy your movie! Have fun! 🎬            ")
    print("=====================================================")
else:
    print("\nNot enough seats available.")
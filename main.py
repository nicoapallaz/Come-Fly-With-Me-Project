#First 5 seats are first class
#19 and 20 are emergency seats
coachSeats = [6,7,8,9,10,11,12,13,14,15,16,17,18]
firstClassSeats = [1,2,3,4,5]
emergencySeats = [19,20]
takenSeats = []
firstClassFee = 1000000
print("Seats 1-5 are first class.\nSeats 19 and 20 are emergency seats."
      "\nThe rest are coach.")
while len(takenSeats) < 20:
    choice = int(input("Which seat would you like to purchase?: "))
    if choice > 20 or choice < 1:
        print("Not a valid choice.")
    elif choice in firstClassSeats:
        confirmPurchase = input("The first class fee is " + str(firstClassFee) + ", is that fine? ")
        if confirmPurchase.lower() in "yes":
            firstClassSeats.remove(choice)
            takenSeats.append(choice)
            print("Seat " + str(choice) + " has been purchased.")
    elif choice in emergencySeats:
        confirmPurchase = input("Do you confirm to help in case of an emergency? ")
        if confirmPurchase.lower() in "yes":
            emergencySeats.remove(choice)
            takenSeats.append(choice)
            print("Seat " + str(choice) + " has been purchased.")
    elif choice in coachSeats:
        coachSeats.remove(choice)
        takenSeats.append(choice)
        print("Seat " + str(choice) + " has been purchased.")
    else:
        print("This seat has been taken.")
print("All seats have been taken.")
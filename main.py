import uuid

from train import trains, display_trains, search_train
from passenger import Passenger
from booking import Booking
from storage import load_bookings, save_bookings


def calculate_fare(fare, age):

    if age < 12:
        return fare * 0.5

    elif age >= 60:
        return fare * 0.7

    else:
        return fare


def book_ticket():

    display_trains()

    try:
        train_no = int(input("\nEnter Train Number: "))

        train = search_train(train_no)

        if train is None:
            print("Train not found!")
            return

        bookings = load_bookings()

        booked_seats = sum(
            1 for b in bookings
            if b["train_no"] == train_no
        )

        if booked_seats >= train.seats:
            print("Sorry! No seats available.")
            return

        name = input("Enter Passenger Name: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")
        mobile = input("Enter Mobile Number: ")

        if not name.strip() or age <= 0 or not mobile.isdigit() or len(mobile) != 10:
            print("Invalid passenger details!")
            return

        passenger = Passenger(name, age, gender, mobile)

        fare = calculate_fare(train.fare, age)

        pnr = str(uuid.uuid4())[:8].upper()

        booking = Booking(pnr, passenger, train, fare)

        booking_data = {
            "pnr": booking.pnr,
            "name": passenger.name,
            "age": passenger.age,
            "gender": passenger.gender,
            "mobile": passenger.mobile,
            "train_no": train.train_no,
            "train_name": train.name,
            "source": train.source,
            "destination": train.destination,
            "fare": fare
        }

        bookings.append(booking_data)

        save_bookings(bookings)

        print("\nTICKET BOOKED SUCCESSFULLY!")
        print("Your PNR Number:", pnr)
        print("Passenger Name:", name)
        print("Train:", train.name)
        print("Fare: ₹", fare)

    except ValueError:
        print("Please enter valid information!")


def view_seats():

    display_trains()

    try:
        train_no = int(input("\nEnter Train Number: "))

        train = search_train(train_no)

        if train is None:
            print("Train not found!")
            return

        bookings = load_bookings()

        booked = sum(
            1 for b in bookings
            if b["train_no"] == train_no
        )

        print("Total Seats:", train.seats)
        print("Booked Seats:", booked)
        print("Available Seats:", train.seats - booked)

    except ValueError:
        print("Invalid train number!")


def cancel_ticket():

    pnr = input("Enter PNR Number: ").strip().upper()

    bookings = load_bookings()

    for booking in bookings:

        if booking["pnr"] == pnr:

            bookings.remove(booking)

            save_bookings(bookings)

            print("Ticket cancelled successfully!")
            return

    print("Booking not found!")


def check_pnr():

    pnr = input("Enter PNR Number: ").strip().upper()

    bookings = load_bookings()

    for booking in bookings:

        if booking["pnr"] == pnr:

            print("\nBOOKING FOUND")
            print("Passenger:", booking["name"])
            print("Train:", booking["train_name"])
            print("From:", booking["source"])
            print("To:", booking["destination"])
            print("Fare: ₹", booking["fare"])
            return

    print("PNR not found!")


def view_bookings():

    bookings = load_bookings()

    if not bookings:
        print("No bookings available!")
        return

    for booking in bookings:

        print("\n--------------------------")
        print("PNR:", booking["pnr"])
        print("Passenger:", booking["name"])
        print("Train:", booking["train_name"])
        print("From:", booking["source"])
        print("To:", booking["destination"])
        print("Fare: ₹", booking["fare"])


def search_passenger():

    name = input("Enter Passenger Name: ").strip().lower()

    bookings = load_bookings()

    found = False

    for booking in bookings:

        if name in booking["name"].lower():

            print("\nPassenger Found")
            print("Name:", booking["name"])
            print("PNR:", booking["pnr"])
            print("Train:", booking["train_name"])

            found = True

    if not found:
        print("Passenger not found!")


def main():

    while True:

        print("\n===================================")
        print("     RAILWAY RESERVATION SYSTEM")
        print("===================================")

        print("1. View Available Trains")
        print("2. Search Train")
        print("3. View Available Seats")
        print("4. Book Ticket")
        print("5. Cancel Ticket")
        print("6. Check PNR Status")
        print("7. View Booking Details")
        print("8. Search Passenger")
        print("9. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":

            display_trains()

        elif choice == "2":

            try:
                train_no = int(input("Enter Train Number: "))

                train = search_train(train_no)

                if train:
                    print("Train Name:", train.name)
                    print("From:", train.source)
                    print("To:", train.destination)
                else:
                    print("Train not found!")

            except ValueError:
                print("Enter a valid train number!")

        elif choice == "3":

            view_seats()

        elif choice == "4":

            book_ticket()

        elif choice == "5":

            cancel_ticket()

        elif choice == "6":

            check_pnr()

        elif choice == "7":

            view_bookings()

        elif choice == "8":

            search_passenger()

        elif choice == "9":

            print("Thank you for using Railway Reservation System!")
            break

        else:

            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
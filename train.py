class Train:

    def __init__(self, train_no, name, source, destination, fare, seats):
        self.train_no = train_no
        self.name = name
        self.source = source
        self.destination = destination
        self.fare = fare
        self.seats = seats


trains = [
    Train(101, "Deccan Express", "Pune", "Mumbai", 450, 10),
    Train(102, "Godavari Express", "Pune", "Nashik", 350, 12),
    Train(103, "Intercity Express", "Mumbai", "Pune", 500, 15)
]


def display_trains():

    print("\nAVAILABLE TRAINS")

    for train in trains:
        print("--------------------------------")
        print("Train Number:", train.train_no)
        print("Train Name:", train.name)
        print("From:", train.source)
        print("To:", train.destination)
        print("Fare: ₹", train.fare)
        print("Total Seats:", train.seats)


def search_train(train_no):

    for train in trains:
        if train.train_no == train_no:
            return train

    return None
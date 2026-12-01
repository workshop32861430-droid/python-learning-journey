#29 November 2026
#EVENT REGISTRATION AND SEAT ALLOCATION SYSTEM

class Event:
    def __init__(self, registration_id, name, seat_no):
        self.id = registration_id
        self.name = name
        self.seat_no = seat_no


vacancy = int(input("Enter event seating capacity:"))

confirmed = []
waiting = []
free_seats = []

for s in range (1, vacancy+1):
    free_seats.append(s)

total_registrations = 0
cancelled_count = 0


def is_duplicate(registration_id):
    for p in confirmed:
        if p.id == registration_id:
            return True
    for p in waiting:
        if p.id == registration_id:
            return True
    return False


def register():
    global total_registrations
    registration_id = int(input("\nEnter Registration ID:"))
    if is_duplicate(registration_id):
        print("Duplication Registration ID! Registration rejected.")
    else:
        name = input("Enter Participant Name:").strip()
        total_registrations += 1

    if len(free_seats) > 0:
        allocated_seat = free_seats.pop(0)
        confirmed.append(Event(registration_id, name, allocated_seat))

        print("Registration Successful!")
        print(f"Seat allocated: {allocated_seat}")
    else:
        waiting.append(Event(registration_id, name, None))
        print("\nAll seats are occupied")
        print("Adding to the waiting list.")

def cancel_registration():
    global cancelled_count

    registration_id = int(input("\nEnter Registration ID to cancel:"))
    for participant in confirmed:
        if participant.id == registration_id:
            freed_seat = participant.seat_no
            confirmed.remove(participant)
            cancelled_count += 1
            print("\nRegistration Cancelled Successfully!")

            if len(waiting) > 0:
                promoted = waiting.pop(0)
                promoted.seat_no = freed_seat
                confirmed.append(promoted)
            
                print(f"\nParticipant {promoted.id} - {promoted.name}")
                print("has been promoted to the waiting list.")
                print(f"\nNew seat allocated : {promoted.seat_no}")
            else:
                free_seats.append(freed_seat)
                free_seats.sort()

       
            for paticipant in waiting:
                if participant.id == registration_id:
                    waiting.remove(paticipant)
                    cancelled_count += 1
                    print("\nRegistration Cancelled Successfully!")
                    return
                print("\nRegistration ID not found")

def confirmed_participants():
    

    print("\nCONFIRMED PARTICIPANTS")
    print("----------------------")
    if len(confirmed) == 0:
        print("No confirmed participants")
        return
    for participant in confirmed:
        print(f"{participant.id} - {participant.name}")

def waiting_list():
    print("\nWAITING PARTICIPANTS")
    print("----------------------")
    if len(waiting) == 0:
        print("Waiting list is empty.")
        return
    for participant in waiting:
        print(f"{participant.id} - {participant.name}")

def search_participant():
    registration_id = int(input("\nEnter Registration ID to search:"))
    for participant in confirmed:
        if participant.id == registration_id:
            print(f"Confirmed: {participant.id} - {participant.name} (Seat {participant.seat_no})")
            return
        for participant in waiting:
            if participant.id == registration_id:
                print(f"Waiting: {participant.id} - {participant.name}")      
                return
            print("Registration ID not found")


def display_statistics():
    print("\nEVENT STATISTICS")
    print("--------------------")
    print(f"Total Registrations : {total_registrations}")
    print(f"Confirmed Participants : {len(confirmed)}")
    print(f"Waiting Participants : {len(waiting)}")
    print(f"Available Seats : {len(free_seats)}")
    print(f"Cancelled Registrations : {cancelled_count}")


while True:
    print("\n1. Register Participant")
    print("2. Cancel Registration")
    print("3. Display Confirmed Participants")
    print("4. Display Waiting List")
    print("5. Display Statistics")
    print("6. Exit")

    Choice = input("Enter Choice: ").strip()

    match Choice:
        case "1":
            register()
        case "2":
            cancel_registration()
        case "3":
            confirmed_participants()
        case "4":
            waiting_list()
        case "5":
            display_statistics()
        case "6":
            print("Exiting.....")
            break
        case _:
            print("Invalid Choice")
        

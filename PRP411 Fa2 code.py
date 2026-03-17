class EventPlanner:
    def __init__(self):
        self.events = {}

    def add_event(self, event_name):
        self.events[event_name] = []
        print("Event successfully added")

    def register_for_event(self, event_name, attendee_name):
        if event_name in self.events:
            self.events[event_name].append(attendee_name)
            print("Attendee Added")
        else:
            print("Event not found.")

    def list_events(self):
        print("Current Events:")
        for event in self.events:
            print(event)

    def view_attendees(self, event_name):
        if event_name in self.events:
            print(f"Attendees for {event_name}:")
            for attendee in self.events[event_name]:
                print(attendee)
        else:
            print("Event not found.")

    def search_event(self, event_name):
        if event_name in self.events:
            print(f"{event_name} found.")
        else:
            print(f"{event_name} not found.")


def main():
    planner = EventPlanner()

    while True:
        print("\nOptions:")
        print("1. Add Event")
        print("2. Register for the Event")
        print("3. List Current Events")
        print("4. View Attendees in Event")
        print("5. Search for Event")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            event_name = input("Enter event name: ")
            planner.add_event(event_name)
        elif choice == "2":
            event_name = input("Enter event name: ")
            attendee_name = input("Enter attendee name: ")
            planner.register_for_event(event_name, attendee_name)
        elif choice == "3":
            planner.list_events()
        elif choice == "4":
            event_name = input("Enter event name: ")
            planner.view_attendees(event_name)
        elif choice == "5":
            event_name = input("Enter event name to search: ")
            planner.search_event(event_name)
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

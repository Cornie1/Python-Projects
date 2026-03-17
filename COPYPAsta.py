event_id = 0
events = {}
 
def get_new_event_id():
    global event_id
    event_id += 1
    return event_id
 
def add_event():
    name = input("Enter event name")
    max_attendees = int(input("Enter the maximum attendess:"))
    events[get_new_event_id()] = {"name": name,"max_attendees" : max_attendees, "attendees" : []}
    print("Event added successfully")
 
def register_for_event(event_id, attendee_name):
   
    if event_id in events:
       event = events[event_id]
       if len(event["attendees"]) < event["max_attendees"]:
             event["attendees"].append(attendee_name)
             print(f"{attendee_name} registered successfully for {event['name']}")
       else:
             print(f"Sorry, {event['name']} is full!")
    else:
        print("Invalid event ID!")
 
def list_events():
    if not events:
      print("No events found!")
      return
    print("Available Events:")
    for event_id, event in events.items():
        available_spots = event["max_attendees"] - len(event["attendees"])
        print(f"Event ID: {event_id}, Name: {event['name']}, Available Spots: {available_spots}")  
 
 
def view_event_attendees(event_id):
    if event_id in events:
       event = events[event_id]
    if not event["attendees"]:
      print(f"No attendees registered for {event['name']} yet!")
      return
    print(f"Attendees for {event['name']}:")
    for attendee in event["attendees"]:
      print(attendee)
    else:
      print("Invalid event ID!")
 
def search_events(keyword):
    matching_events = []
    for event_id, event in events.items():
      if keyword.lower() in event["name"].lower():
         matching_events.append(event)
      if not matching_events:
         print(f"No events found matching '{keyword}'")
         return
      print(f"Events matching '{keyword}':")
      for event in matching_events:
         print(f"- {event['name']}")    
 
while True:
  print("\nEvent Management System")
  print("1. Add Event")
  print("2. Register for Event")
  print("3. List Events")
  print("4. View Event Attendees")
  print("5. Search Events")
  print("6. Exit")
  choice = input("Enter your choice: ")
 
  if choice == "1":
    add_event()
  elif choice == "2":
    event_id = input("Enter event ID: ")
    attendee_name = input("Enter attendee name: ")
    register_for_event(int(event_id), str(attendee_name))
  elif choice == "3":
    list_events()
  elif choice == "4":
    event_id = input("Enter event ID: ")
    view_event_attendees(int(event_id))
  elif choice == "5":
    keyword = input("Enter search keyword: ")
    search_events(keyword)
  elif choice == "6":
      print("Exiting program.")
      break
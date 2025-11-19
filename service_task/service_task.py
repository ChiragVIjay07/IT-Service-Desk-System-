import datetime
import json
import os

NEXT_TICKET_NUMBER = 1000
TICKET_LIST = [] 
DATA_FILE = "tickets.json" 

def create_ticket_data(name, issue):
    global NEXT_TICKET_NUMBER 
    
    ticket_id = f"T-{NEXT_TICKET_NUMBER}"
    NEXT_TICKET_NUMBER += 1 

    time_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    new_ticket = {
        "ID": ticket_id,
        "EmployeeName": name,
        "IssueDescription": issue,
        "DateCreated": time_stamp,
        "Status": "Open", 
        "Resolution": "N/A"
    }
    
    return new_ticket

def load_data():
    global NEXT_TICKET_NUMBER
    
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as file:
                global TICKET_LIST 
                TICKET_LIST = json.load(file)
                
            if TICKET_LIST:
                max_num = 0
                for ticket in TICKET_LIST:
                    try:
                        num_part = int(ticket['ID'].split('-')[-1]) 
                        if num_part > max_num:
                            max_num = num_part
                    except:
                        continue
                
                NEXT_TICKET_NUMBER = max_num + 1
                print(f"Loaded {len(TICKET_LIST)} tickets. Next ID is T-{NEXT_TICKET_NUMBER}.")
                
        except json.JSONDecodeError:
            print("Error reading saved data. Starting with an empty list.")
    else:
        print("No saved file found. Starting a new system.")

def save_data():
    with open(DATA_FILE, 'w') as file:
        json.dump(TICKET_LIST, file, indent=4)
    print("\nData saved successfully!")

def submit_new_ticket():
    print("\n--- SUBMIT NEW TICKET ---")
    name = input("Your Name: ")
    issue = input("Describe the issue: ")
    
    new_ticket = create_ticket_data(name, issue)
    TICKET_LIST.append(new_ticket) 
    
    print(f"\nTicket Submitted! Your ID is: {new_ticket['ID']}")

def update_status():
    print("\n--- UPDATE TICKET STATUS ---")
    target_id = input("Enter the Ticket ID (e.g., T-1000) to update: ").strip().upper()
    
    found_ticket = None
    for ticket in TICKET_LIST:
        if ticket['ID'] == target_id:
            found_ticket = ticket
            break 
            
    if found_ticket:
        print(f"\nFound Ticket {found_ticket['ID']}. Current Status: {found_ticket['Status']}")
        
        new_status = input("Enter new status ('Closed') or leave blank to keep 'Open': ").strip().title()
        
        if new_status == 'Closed':
            found_ticket['Status'] = 'Closed'
            resolution = input("Enter resolution details: ")
            found_ticket['Resolution'] = resolution
            print(f"\nTicket {target_id} marked as CLOSED.")
        else:
            found_ticket['Status'] = 'Open'
            print(f"\nTicket {target_id} status confirmed as OPEN.")
            
    else:
        print(f"\nERROR: Ticket ID '{target_id}' not found.")

def show_tickets(status_filter):
    
    print(f"\n--- {status_filter.upper()} TICKETS ---")
    found_count = 0
    
    for ticket in TICKET_LIST:
        if ticket['Status'] == status_filter:
            found_count += 1
            print("-" * 25)
            print(f"ID: {ticket['ID']} | By: {ticket['EmployeeName']}")
            print(f"  Issue: {ticket['IssueDescription']}")
            print(f"  Date: {ticket['DateCreated']}")
            if status_filter == "Closed":
                 print(f"  Resolution: {ticket['Resolution']}")
                 
    if found_count == 0:
        print(f"No {status_filter} tickets currently here.")

def run_system():
    
    load_data() 

    while True:
        print(" Service Desk System Menu ")
        print("1. Submit a New Ticket")
        print("2. Update Ticket Status (Resolve)")
        print("3. View Open Tickets")
        print("4. View Closed Tickets")
        print("5. Exit and Save Data")
        print("----------------------------------")
        
        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            submit_new_ticket()
        elif choice == '2':
            update_status()
        elif choice == '3':
            show_tickets("Open") 
        elif choice == '4':
            show_tickets("Closed") 
        elif choice == '5':
            save_data()
            print("Goodbye! System shutting down.")
            break 
        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    run_system()
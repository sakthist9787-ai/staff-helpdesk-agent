"""School Staff Help Desk Agent - step 1: three tools (all data is invented)."""

HANDBOOK = {
    "Arrival and Sign-in": "Staff arrive by 7:30 AM and sign in at the front office.",
    "Sick Leave": "Call the office before 6:30 AM if you are sick.",
    "Student Pickup": "Only adults on the approved list may pick up a student.",
    "Playground Duty": "At least two staff members must be outside during recess.",
}

CONTACTS = {
    "it": "IT Desk, extension 101",
    "office": "Front Office, extension 100",
    "nurse": "School Nurse, extension 102",
}

tickets = []


def search_handbook(topic):
    """Return the policy whose title contains the topic."""
    for title, rule in HANDBOOK.items():
        if topic.strip() and topic.lower() in title.lower():
            return f"{rule} (Source: {title})"
    return "I don't know. That is not in the handbook."


def create_ticket(problem):
    """Save a support ticket in a pretend ServiceNow-style list."""
    number = f"INC{len(tickets) + 1:04d}"
    tickets.append({"number": number, "problem": problem, "status": "New"})
    return f"Ticket {number} created: {problem}"


def find_contact(team):
    """Look up a contact in a pretend Salesforce-style table."""
    return CONTACTS.get(team.strip().lower(), "No contact found.")


if __name__ == "__main__":
    print(search_handbook("sick"))
    print(create_ticket("The projector in my room is broken"))
    print(find_contact("IT"))
    print(search_handbook("dogs"))

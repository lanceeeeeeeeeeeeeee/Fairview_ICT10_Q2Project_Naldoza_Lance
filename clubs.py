from pyscript import document

# Dictionary containing all club information with details like moderator, meeting times, location, members, and category
club_info = {
    "Science Club": {
        "name": "Science Club",
        "moderator": "Ms. Jameelyn Maramag",
        "meeting_dates": "Tuesdays (3:00 PM - 4:00 PM)",
        "location": "Room 404",
        "members": "18",
        "category": "Academic"
    },
    "Math Club": {
        "name": "Math Club",
        "moderator": "Ms. Yannis Fernandez",
        "meeting_dates": "Wednesdays & Fridays (3:00 PM - 4:00 PM)",
        "location": "Room 406",
        "members": "23",
        "category": "Academic"
    },
    "Communication Arts Club": {
        "name": "Communication Arts Club",
        "moderator": "Mr. Nichol Gabuya",
        "meeting_dates": "Monday (2:30 PM - 4:30 PM)",
        "location": "Room 404",
        "members": "16",
        "category": "Academic"
    },
    "Social Science Club": {
        "name": "Social Science Club",
        "moderator": "Mr. Roberto Lim",
        "meeting_dates": "Tues & Thurs (3:00 PM - 4:00 PM)",
        "location": "Room 409",
        "members": "21",
        "category": "Academic"
    },
    "Glee Club": {
        "name": "Glee Club",
        "moderator": "Mr. Denver Martin",
        "meeting_dates": "Mon & Fri (3:00 PM - 4:30 PM)",
        "location": "HS Music Room",
        "members": "28",
        "category": "Extra-Curricular"
    },
    "Dance Club": {
        "name": "Dance Club",
        "moderator": "Mr. Alfred Cases",
        "meeting_dates": "Tues (3:00 PM - 4:30 PM)",
        "location": "Theatro Presciosa",
        "members": "27",
        "category": "Extra-Curricular"
    },
    "Marching Band": {
        "name": "Marching Band",
        "moderator": "Mr. Emilio Alumno",
        "meeting_dates": "Mon, Tues, Wed (3:00 PM - 4:30 PM)",
        "location": "Marching Band Room",
        "members": "42",
        "category": "Extra-Curricular"
    },
    "Cadet Officer Candidate Corps": {
        "name": "Cadet Officer Candidate Corps",
        "moderator": "SSgt. Jemima David",
        "meeting_dates": "Wed (2:30 PM - 4:30 PM)",
        "location": "Quadrangle / Theatro Presciosa / 4th Floor Hallway",
        "members": "15",
        "category": "Extra-Curricular"
    },
    "Basketball Varsity": {
        "name": "Basketball Varsity",
        "moderator": "Mr. Adrian Ruiz",
        "meeting_dates": "Mon (3:00 PM - 5:00 PM)",
        "location": "Quadrangle",
        "members": "16",
        "category": "Extra-Curricular"
    },
    "Volleyball Varsity": {
        "name": "Volleyball Varsity",
        "moderator": "Mr. Adrian Ruiz",
        "meeting_dates": "Wed (3:00 PM - 4:00 PM)",
        "location": "Quadrangle",
        "members": "23",    
        "category": "Extra-Curricular"
    }
}

# Function that displays club information when the button is clicked
def show_club_info(e):
    # Get the selected club from the dropdown and the result display area
    sel = document.getElementById("clubSelect")
    club = sel.value
    result_div = document.getElementById("result")

    # Check if a club was selected
    if not club:
        result_div.innerText = "Please select a club."
        return

    # Get the club's information from the dictionary
    info = club_info.get(club)
    if not info:
        result_div.innerText = "No information available."
        return

    # Display the club information in a formatted text output
    result_div.innerText = (
        f"Club Name: {info['name']}\n"
        f"Moderator: {info['moderator']}\n"
        f"Meeting Dates: {info['meeting_dates']}\n"
        f"Location: {info['location']}\n"
        f"Members: {info['members']}\n"
        f"Category: {info['category']}"
    )
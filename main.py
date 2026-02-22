from pyscript import document, display

# CALVIN
def signUp(e):
    document.getElementById("output").innerHTML = ""

    username = document.getElementById("user").value
    password = document.getElementById("pass").value

    username_length = 0
    for _ in username:
        username_length += 1

    if username_length < 7:
        display("Your username must be at least 7 characters long.", target="output")
        return

    password_length = 0
    has_letter = False
    has_number = False

    for ch in password:
        password_length += 1
        if ch.isalpha():
            has_letter = True
        if ch.isdigit():
            has_number = True

    if password_length < 10:
        display("Your password must be at least 10 characters long.", target="output")
        return
    if not has_letter:
        display("Your password must contain at least one letter.", target="output")
        return
    if not has_number:
        display("Your password must contain at least one number.", target="output")
        return
    display("You have officially signed up!", target="output")

# CALVIN
def teamChecker(e):
    document.getElementById("output").innerHTML = ""
    

    reg_selected = document.querySelector("input[name='registration']:checked")
    med_selected = document.querySelector("input[name='medical']:checked")

    grade = document.getElementById("grade_select").value
    section = document.getElementById("section_select").value

    if not reg_selected or not med_selected:
        display(f"Please answer the registration and medical questions.", target="output")
        return

    registered = reg_selected.value == "yes"
    medical = med_selected.value == "yes"

    if not grade:
        display(f"Please select your grade.", target="output")
        return

    if grade not in ["7", "8", "9", "10"]:
        display(f"Only Grades 7–10 are eligible for Intramurals.", target="output")
        return

    if registered and medical:
        if not section:
            display(f"Please select your section to know your Intramurals team.", target="output")
            return
        team_map = {
            "Ruby": "Yellow Tigers",
            "Topaz": "Red Bulldogs",
            "Emerald": "Blue Bears",
            "Sapphire": "Green Hornets"
        }
        team = team_map.get(section)
        team_images = {
            "Yellow Tigers": "images/yellow_tigers.jpg",
            "Red Bulldogs": "images/red_bulldogs.jpg",
            "Blue Bears": "images/blue_bears.jpg",
            "Green Hornets": "images/green_hornets.jpg"
        }
        img_path = team_images.get(team)
        if img_path:
            document.getElementById("output").innerHTML += f"<img src='{img_path}' width='150'>"
        if not team:
            display("Invalid section selected.", target="output")
            return
        display(f"Congratulations! You are eligible for Intramurals.", target="output")
        display(f"Your assigned team is {team}.", target="output")
    else:
        if not registered and not medical:
            display(f"You must register online and secure a medical clearance.", target="output")
        elif not registered:
            display(f"You must register online.", target="output")
        elif not medical:
            display(f"You must secure a medical clearance.", target="output")

# PHOEBE
def playerList(e):
    document.getElementById("output").innerHTML = ""
    
    players = [
        "Abdullah, Jalainie",
        "Abeleda, Leona",
        "Arce, Renzo",
        "Arias, Caleb",
        "Bonzon, Cedric",
        "Cajucom, Martina",
        "Catimbang, Phoebe",
        "Choi, Sang-Heon",
        "Cotioco, Sean",
        "Daradal, Allen",
        "Enriquez, Alejandro",
        "Escobar, Skyler",
        "Espina, Khloe",
        "Gano, Shino",
        "Garcia, Calvin",
        "Kaur, Simrandip",
        "Ong, Sebastian",
        "Rufo, Carl",
        "Sanchez, Miguel",
        "Santos, Ramon",
        "Tan, Deryck",
        "Vilale, Beatrix",
        "Yao, Harmony",
        "Zosa, Ivy"
    ]

    for i in players:
        display(i, target="output")
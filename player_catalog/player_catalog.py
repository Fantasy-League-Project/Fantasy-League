import random
scoring_rules = {
    "minimum_points": 10,
    "maximum_points": 30,
    "total_rounds": 5,
    "scoring_method": "Random"
}
player_scoring_weights = {
    "runs": 1,
    "wickets": 25,
    "catches": 10,
    "run_outs": 15
}
players = {
    "P001": {
        "name": "Virat Kohli",
        "country": "India",
        "team": "India",
        "role": "Batsman",
        "batting_style": "Right Hand",
        "bowling_style": None,
        "status": "Active"
    },
    "P002": {
        "name": "Rohit Sharma",
        "country": "India",
        "team": "India",
        "role": "Batsman",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Off Break",
        "status": "Active"
    },
    "P003": {
        "name": "Shubman Gill",
        "country": "India",
        "team": "India",
        "role": "Batsman",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Off Break",
        "status": "Active"
    },
    "P004": {
        "name": "Suryakumar Yadav",
        "country": "India",
        "team": "India",
        "role": "Batsman",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Medium",
        "status": "Active"
    },
    "P005": {
        "name": "KL Rahul",
        "country": "India",
        "team": "India",
        "role": "Wicketkeeper",
        "batting_style": "Right Hand",
        "bowling_style": None,
        "status": "Active"
    },
    "P006": {
        "name": "Rishabh Pant",
        "country": "India",
        "team": "India",
        "role": "Wicketkeeper",
        "batting_style": "Left Hand",
        "bowling_style": None,
        "status": "Active"
    },
    "P007": {
        "name": "Hardik Pandya",
        "country": "India",
        "team": "India",
        "role": "All-Rounder",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Fast Medium",
        "status": "Active"
    },
    "P008": {
        "name": "Ravindra Jadeja",
        "country": "India",
        "team": "India",
        "role": "All-Rounder",
        "batting_style": "Left Hand",
        "bowling_style": "Left Arm Orthodox",
        "status": "Active"
    },
    "P009": {
        "name": "Axar Patel",
        "country": "India",
        "team": "India",
        "role": "All-Rounder",
        "batting_style": "Left Hand",
        "bowling_style": "Left Arm Orthodox",
        "status": "Active"
    },
    "P010": {
        "name": "Jasprit Bumrah",
        "country": "India",
        "team": "India",
        "role": "Bowler",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Fast",
        "status": "Active"
    },
    "P011": {
        "name": "Mohammed Shami",
        "country": "India",
        "team": "India",
        "role": "Bowler",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Fast",
        "status": "Active"
    },
    "P012": {
        "name": "Kuldeep Yadav",
        "country": "India",
        "team": "India",
        "role": "Bowler",
        "batting_style": "Left Hand",
        "bowling_style": "Left Arm Wrist Spin",
        "status": "Active"
    },
    "P013": {
        "name": "Pat Cummins",
        "country": "Australia",
        "team": "Australia",
        "role": "Bowler",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Fast",
        "status": "Active"
    },
    "P014": {
        "name": "Mitchell Starc",
        "country": "Australia",
        "team": "Australia",
        "role": "Bowler",
        "batting_style": "Left Hand",
        "bowling_style": "Left Arm Fast",
        "status": "Active"
    },
    "P015": {
        "name": "Travis Head",
        "country": "Australia",
        "team": "Australia",
        "role": "Batsman",
        "batting_style": "Left Hand",
        "bowling_style": "Right Arm Off Break",
        "status": "Active"
    },
    "P016": {
        "name": "Steve Smith",
        "country": "Australia",
        "team": "Australia",
        "role": "Batsman",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Leg Break",
        "status": "Active"
    },
    "P017": {
        "name": "Glenn Maxwell",
        "country": "Australia",
        "team": "Australia",
        "role": "All-Rounder",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Off Break",
        "status": "Active"
    },
    "P018": {
        "name": "David Warner",
        "country": "Australia",
        "team": "Australia",
        "role": "Batsman",
        "batting_style": "Left Hand",
        "bowling_style": "Right Arm Leg Break",
        "status": "Active"
    },
    "P019": {
        "name": "Kane Williamson",
        "country": "New Zealand",
        "team": "New Zealand",
        "role": "Batsman",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Off Break",
        "status": "Active"
    },
    "P020": {
        "name": "Trent Boult",
        "country": "New Zealand",
        "team": "New Zealand",
        "role": "Bowler",
        "batting_style": "Right Hand",
        "bowling_style": "Left Arm Fast Medium",
        "status": "Active"
    },"P021": {
        "name": "Daryl Mitchell",
        "country": "New Zealand",
        "team": "New Zealand",
        "role": "All-Rounder",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Medium",
        "status": "Active"
    },
    "P022": {
        "name": "Jos Buttler",
        "country": "England",
        "team": "England",
        "role": "Wicketkeeper",
        "batting_style": "Right Hand",
        "bowling_style": None,
        "status": "Active"
    },
    "P023": {
        "name": "Joe Root",
        "country": "England",
        "team": "England",
        "role": "Batsman",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Off Break",
        "status": "Active"
    },
    "P024": {
        "name": "Ben Stokes",
        "country": "England",
        "team": "England",
        "role": "All-Rounder",
        "batting_style": "Left Hand",
        "bowling_style": "Right Arm Fast Medium",
        "status": "Active"
    },
    "P025": {
        "name": "Jofra Archer",
        "country": "England",
        "team": "England",
        "role": "Bowler",
        "batting_style": "Right Hand",
        "bowling_style": "Right Arm Fast",
        "status": "Active"
    },
    "P026": {
        "name": "Babar Azam",
        "country": "Pakistan",
        "team": "Pakistan",
        "role": "Batsman",
        "batting_style": "Right Hand",
        "bowling_style": None,
        "status": "Active"
    },
    "P027": {
        "name": "Shaheen Shah Afridi",
        "country": "Pakistan",
        "team": "Pakistan",
        "role": "Bowler",
        "batting_style": "Left Hand",
        "bowling_style": "Left Arm Fast",
        "status": "Active"
    },
    "P028": {
        "name": "Mohammad Rizwan",
        "country": "Pakistan",
        "team": "Pakistan",
        "role": "Wicketkeeper",
        "batting_style": "Right Hand",
        "bowling_style": None,
        "status": "Active"
    },
    "P029": {
        "name": "Shakib Al Hasan",
        "country": "Bangladesh",
        "team": "Bangladesh",
        "role": "All-Rounder",
        "batting_style": "Left Hand",
        "bowling_style": "Left Arm Orthodox",
        "status": "Active"
    },
    "P030": {
        "name": "Kagiso Rabada",
        "country": "South Africa",
        "team": "South Africa",
        "role": "Bowler",
        "batting_style": "Left Hand",
        "bowling_style": "Right Arm Fast",
        "status": "Active"
    }
}

users = {
    "U001": {
        "name": "Rahul",
        "selected_players": []
    },
    "U002": {
        "name": "Aman",
        "selected_players": []
    }
}

player_points = {}

def calculate_total_points(player_id):

    if player_id not in player_points:
        return 0

    total = 0

    for points in player_points[player_id].values():
        total += points

    return total


def generate_points():
    return random.randint(scoring_rules["minimum_points"],scoring_rules["maximum_points"])


def display_scoring_rules():

    print("\n========== SCORING RULES ==========")

    for rule, value in scoring_rules.items():
        print(f"{rule}: {value}")


def display_players():
    if not players:
        print("No Player Found")
        return

    print(" \n                     |   Players Catalog  |                      \n ")
    print(
        f"{'ID':<8}"
        f"{'NAME':<23}"
        f"{'COUNTRY':<16}"
        f"{'TEAM':<16}"
        f"{'ROLE':<16}"
        f"{'STATUS':<16}"
    )
    print("-"*89)
    for player_id,details in players.items():
        print(
            f"{player_id:<8}"
            f"{details['name']:<23}"
            f"{details['country']:<16}"
            f"{details['team']:<16}"
            f"{details['role']:<16}"
            f"{details['status']:<10}"
        )


def get_player_by_id(player_id):
    return players.get(player_id)


def get_players_by_role(role):
    result={}
    for player_id,details in players.items():
        if details["role"].lower() == role.lower():
            result[player_id]=details
    return result


def get_players_by_team(team):

    result = {}

    for player_id, details in players.items():

        if details["team"].lower() == team.lower():
            result[player_id] = details

    return result


def add_player(name, country, team, role, batting_style, bowling_style):
    # Generate a unique player ID
    next_id = max(
        [int(player_id[1:]) for player_id in players],
        default=0
    ) + 1

    player_id = f"P{next_id:03d}"

    new_player = {
        "name": name,
        "country": country,
        "team": team,
        "role": role,
        "batting_style": batting_style,
        "bowling_style": bowling_style,
        "status": "Active"
    }

   
    players[player_id] = new_player

    return player_id


def update_player(player_id, updated_details):

    if player_id not in players:
        return False

    allowed_fields = [
        "name",
        "country",
        "team",
        "role",
        "batting_style",
        "bowling_style"
    ]

    for field, value in updated_details.items():
        if field in allowed_fields:
            players[player_id][field] = value

    return True

def change_player_status(player_id, status):

    if player_id not in players:
        return False

    if status.lower() not in ["active", "inactive"]:
        return False

    players[player_id]["status"] = status.capitalize()

    return True

def delete_player(player_id, tournament_player_ids):

    if player_id not in players:
        return False

    if player_id in tournament_player_ids:
        print("Cannot delete player. Player is associated with a tournament.")
        return False

    del players[player_id]

    return True


def get_players_by_country(country):

    result = {}

    for player_id, details in players.items():

        if details["country"].lower() == country.lower():
            result[player_id] = details

    return result

def search_player_by_name(name):

    result = {}

    for player_id, details in players.items():

        if name.lower() in details["name"].lower():
            result[player_id] = details

    return result

def get_active_players():

    result = {}

    for player_id, details in players.items():

        if details["status"] == "Active":
            result[player_id] = details

    return result


if __name__ =="__main__":

    display_players()

    print("\n       PLAYER SEARCH       \n")

    player = get_player_by_id("P001")

    if player:
        print("Player Found :", player['name'])
    else:
        print("Player not Found")

    print("\n       Bowlers     \n")
    bowlers = get_players_by_role("Bowler")

    for player_id, details in bowlers.items():
        print(player_id, "-", details["name"])
    
    print("\n       INDIAN PLAYERS      \n")

    indian_players = get_players_by_country("India")

    for player_id, details in indian_players.items():
            print(player_id, "-", details["name"])
    
    display_scoring_rules()
from player_catalog.player_catalog import (
    players,
    users,
    get_player_by_id,
    get_active_players
)
TEAM_SIZE = 5


def validate_team(selected_player_ids):

    # Check exactly 5 players
    if len(selected_player_ids) != TEAM_SIZE:
        return False, "You must select exactly 5 players."

    # Check duplicate selections
    if len(selected_player_ids) != len(set(selected_player_ids)):
        return False, "Duplicate player selection is not allowed."

    # Check whether players exist and are active
    for player_id in selected_player_ids:

        player = get_player_by_id(player_id)

        if player is None:
            return False, f"Invalid player ID: {player_id}"

        if player["status"] != "Active":
            return False, f"{player['name']} is inactive."

    return True, "Team validation successful!"


def select_team(user_id, selected_player_ids):

    # Check user existence
    if user_id not in users:
        return False, "User does not exist."

    # Prevent changing an already selected team
    if len(users[user_id]["selected_players"]) > 0:
        return False, "User has already selected a team."

    # Validate selection
    valid, message = validate_team(selected_player_ids)

    if not valid:
        return False, message

    # Store team
    users[user_id]["selected_players"] = list(selected_player_ids)

    return True, "Fantasy team selected successfully!\n"


def get_user_team(user_id):

    if user_id not in users:
        return None

    return users[user_id]["selected_players"]


def display_team(user_id):

    if user_id not in users:
        print("User does not exist.")
        return

    selected_players = get_user_team(user_id)

    if not selected_players:
        print("No team selected yet.")
        return

    print("\n========== FANTASY TEAM ==========")
    print("User:", users[user_id]["name"])
    print("-" * 40)

    for player_id in selected_players:

        player = get_player_by_id(player_id)

        if player:
            print(
                f"{player_id:<8} "
                f"{player['name']:<23} "
                f"{player['role']:<16}"
            )


if __name__ == "__main__":
    
    print(players)
    print(users)
    print(get_player_by_id(1))

    print(select_team("U001", ["P001", "P002", "P010"]))

    display_team("U001")

    print("\nRetrieved Team:")
    print(get_user_team("U001"))

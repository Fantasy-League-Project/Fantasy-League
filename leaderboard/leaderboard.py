# Leaderboard Ranking Logic & Display Helpers.

from player_catalog.player_catalog import users, get_player_by_id
from points_engine.points_calculation import get_player_total_points


def calculate_team_points(player_ids):
    # Sum total points across all rounds for a list of player IDs
    total = 0
    for pid in player_ids:
        total += get_player_total_points(pid)
    return total


def get_top_player(player_ids):
    # Return (player_name, points) for the highest-scoring player in a squad.
    best_name = "N/A"
    best_points = -1

    for pid in player_ids:
        pts = get_player_total_points(pid)
        if pts > best_points:
            best_points = pts
            player = get_player_by_id(pid)
            best_name = player["name"] if player else pid

    return best_name, max(best_points, 0)


def generate_leaderboard():
    
    standings = []

    for user_id, user_data in users.items():
        squad = user_data.get("selected_players", [])
        total_points = calculate_team_points(squad)
        top_player_name, top_player_pts = get_top_player(squad)

        standings.append({
            "user_id": user_id,
            "user_name": user_data["name"],
            "squad_size": len(squad),
            "total_points": total_points,
            "top_player": f"{top_player_name} ({top_player_pts})" if squad else "No squad"
        })

    # Sort descending by total_points, then alphabetically by user_name for ties
    standings.sort(key=lambda entry: (-entry["total_points"], entry["user_name"]))

    # Assign 1-based ranks (handling ties cleanly)
    for idx, entry in enumerate(standings):
        if idx > 0 and entry["total_points"] == standings[idx - 1]["total_points"]:
            entry["rank"] = standings[idx - 1]["rank"]
        else:
            entry["rank"] = idx + 1

    return standings


def display_leaderboard(standings=None):
    """Render the formatted leaderboard table to the console."""
    if standings is None:
        standings = generate_leaderboard()

    if not standings:
        print("\nNo users registered in the league yet.")
        return

    print("\n==================== FANTASY LEAGUE LEADERBOARD ====================")
    print(
        f"{'RANK':<6}"
        f"{'USER ID':<10}"
        f"{'MANAGER':<16}"
        f"{'SQUAD':<8}"
        f"{'POINTS':<10}"
        f"{'MVP (PTS)':<22}"
    )
    print("-" * 72)

    for row in standings:
        print(
            f"{row['rank']:<6}"
            f"{row['user_id']:<10}"
            f"{row['user_name']:<16}"
            f"{row['squad_size']:<8}"
            f"{row['total_points']:<10}"
            f"{row['top_player']:<22}"
        )
    print("=" * 72)
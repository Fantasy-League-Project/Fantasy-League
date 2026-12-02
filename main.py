# Main Menu Loop & End-to-End Demo Workflow (Phase 1).

from player_catalog.player_catalog import (
    users,
    player_scoring_weights,
    display_players,
)
from fantasy_team.team_selection import (
    TEAM_SIZE,
    select_team,
    display_team,
)
from points_engine.points_calculation import (
    add_round_stats,
    display_round_stats,
)
from leaderboard.leaderboard import (
    generate_leaderboard,
    display_leaderboard,
)


def display_scoring_weights():
    """Display the active stat-to-point conversion rules."""
    print("\n========== PUBLISHED SCORING WEIGHTS ==========")
    for stat, weight in player_scoring_weights.items():
        print(f"  {stat.replace('_', ' ').title():<15}: {weight} pts")
    print("=" * 47)


def handle_team_selection():
    """CLI prompt wrapper for Operation 1: Select Fantasy Team."""
    print("\n--- Registered Users ---")
    for uid, info in users.items():
        status = f"{len(info['selected_players'])}/{TEAM_SIZE} selected"
        print(f"  {uid}: {info['name']} ({status})")

    user_id = input("\nEnter User ID (e.g., U001): ").strip().upper()

    # Check immediately before asking for player IDs
    if user_id not in users:
        print("\nUser does not exist.")
        return

    if len(users[user_id]["selected_players"]) > 0:
        print(f"\n{users[user_id]['name']} ({user_id}) has already selected a team.")
        return

    display_players()
    raw_ids = input(f"\nEnter {TEAM_SIZE} comma-separated Player IDs (e.g., P001,P002,P005,P007,P010): ")
    selected_ids = [pid.strip().upper() for pid in raw_ids.split(",") if pid.strip()]

    success, message = select_team(user_id, selected_ids)
    print(f"\n{message}")
    if success:
        display_team(user_id)

def handle_round_stats_entry():
    """CLI prompt wrapper for Operation 2: Enter Round Player Stats."""
    round_input = input("\nEnter Round Number (e.g., 1): ").strip()
    if not round_input.isdigit():
        print("Invalid round number.")
        return
    round_no = int(round_input)

    player_id = input("Enter Player ID (e.g., P001): ").strip().upper()
    try:
        runs = int(input("Runs scored: ").strip() or 0)
        wickets = int(input("Wickets taken: ").strip() or 0)
        catches = int(input("Catches taken: ").strip() or 0)
        run_outs = int(input("Run outs: ").strip() or 0)
    except ValueError:
        print("Invalid input. Please enter numeric values for stats.")
        return

    stats = {
        "runs": runs,
        "wickets": wickets,
        "catches": catches,
        "run_outs": run_outs,
    }

    points = add_round_stats(round_no, player_id, stats)
    print(f"\nRecorded Round {round_no} stats for {player_id} -> Earned {points} pts!")


def run_sample_demo():
    """
    End-to-end sample workflow demonstrating all 3 core operations
    with repeatable sample data for manual verification.
    """
    print("\n================ RUNNING SAMPLE DEMO ================")

    # Operation 1: Select Fantasy Teams for U001 (Rahul) and U002 (Aman)
    ok1, msg1 = select_team("U001", ["P001", "P005", "P007", "P010", "P013"])
    print(f"[Team 1 - Rahul (U001)]: {msg1.strip()}")

    ok2, msg2 = select_team("U002", ["P002", "P006", "P008", "P014", "P017"])
    print(f"[Team 2 - Aman  (U002)]: {msg2.strip()}")

    # Operation 2: Record Round 1 Stats (Weights: run=1, wicket=25, catch=10, run_out=15)
    # Rahul's players:
    # P001 (Kohli): 65 runs, 1 catch = 65 + 10 = 75 pts
    # P007 (Hardik): 30 runs, 2 wickets = 30 + 50 = 80 pts
    # P010 (Bumrah): 5 runs, 3 wickets = 5 + 75 = 80 pts
    # Rahul Total = 75 + 80 + 80 = 235 pts
    add_round_stats(1, "P001", {"runs": 65, "wickets": 0, "catches": 1, "run_outs": 0})
    add_round_stats(1, "P007", {"runs": 30, "wickets": 2, "catches": 0, "run_outs": 0})
    add_round_stats(1, "P010", {"runs": 5, "wickets": 3, "catches": 0, "run_outs": 0})

    # Aman's players:
    # P002 (Rohit): 82 runs, 0 wickets = 82 pts
    # P008 (Jadeja): 25 runs, 2 wickets, 1 run_out = 25 + 50 + 15 = 90 pts
    # P014 (Starc): 10 runs, 1 wicket, 1 catch = 10 + 25 + 10 = 45 pts
    # Aman Total = 82 + 90 + 45 = 217 pts
    add_round_stats(1, "P002", {"runs": 82, "wickets": 0, "catches": 0, "run_outs": 0})
    add_round_stats(1, "P008", {"runs": 25, "wickets": 2, "catches": 0, "run_outs": 1})
    add_round_stats(1, "P014", {"runs": 10, "wickets": 1, "catches": 1, "run_outs": 0})

    display_round_stats(1)

    # Operation 3: Calculate & Display Ranked Leaderboard
    standings = generate_leaderboard()
    display_leaderboard(standings)


def main():
    while True:
        print("\n=========== FANTASY LEAGUE POINTS CALCULATOR ===========")
        print("1. View Player Catalog & Scoring Rules")
        print("2. Select Fantasy Team (Operation 1)")
        print("3. View a User's Fantasy Team")
        print("4. Enter Round Player Stats (Operation 2)")
        print("5. View Round Statistics")
        print("6. View Leaderboard (Operation 3)")
        print("7. Run End-to-End Sample Demo")
        print("0. Exit")

        choice = input("\nChoose an option (0-7): ").strip()

        if choice == "1":
            display_players()
            display_scoring_weights()
        elif choice == "2":
            handle_team_selection()
        elif choice == "3":
            uid = input("Enter User ID (e.g., U001): ").strip().upper()
            display_team(uid)
        elif choice == "4":
            handle_round_stats_entry()
        elif choice == "5":
            rnd = input("Enter Round Number: ").strip()
            if rnd.isdigit():
                display_round_stats(int(rnd))
            else:
                print("Invalid round number.")
        elif choice == "6":
            standings = generate_leaderboard()
            display_leaderboard(standings)
        elif choice == "7":
            run_sample_demo()
        elif choice == "0":
            print("Exiting Fantasy League Points Calculator. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number between 0 and 7.")


if __name__ == "__main__":
    main()
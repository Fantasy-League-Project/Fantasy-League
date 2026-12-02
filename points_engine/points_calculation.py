
"""Member 3: Round Statistics & Points Engine."""

from player_catalog.player_catalog import player_scoring_weights


# Stores statistics and points for every round
ROUND_STATS = {}
ROUND_POINTS = {}


# 1. Calculate points based on player performance
def calculate_points(stats):
    total = 0

    for event, weight in player_scoring_weights.items():

        if not isinstance(weight, (int, float)):
            raise TypeError(f"Invalid scoring weight for {event}: {weight}")

        value = stats.get(event, 0)

        if not isinstance(value, (int, float)):
            raise TypeError(f"Invalid statistic for {event}: {value}")

        total += value * weight

    return total


# 2. Add player statistics for a particular round
def add_round_stats(round_no, player_id, stats):
    round_no = int(round_no)
    player_id = str(player_id).strip().upper()

    ROUND_STATS.setdefault(round_no, {})[player_id] = dict(stats)

    points = calculate_points(stats)

    ROUND_POINTS.setdefault(round_no, {})[player_id] = points

    return points


# 3. Get all available rounds
def get_rounds():
    return sorted(ROUND_POINTS.keys())


# 4. Get points of all players in a particular round
def get_round_points(round_no):
    return ROUND_POINTS.get(int(round_no), {})


# 5. Get points of a particular player in a particular round
def get_player_round_points(round_no, player_id):
    return ROUND_POINTS.get(int(round_no), {}).get(str(player_id).strip().upper(), 0)


# 6. Get total points of a player across all rounds
def get_player_total_points(player_id):
    player_id = str(player_id).strip().upper()

    total = 0

    for round_points in ROUND_POINTS.values():
        total += round_points.get(player_id, 0)

    return total


# 7. Display round statistics
def display_round_stats(round_no):
    round_no = int(round_no)

    stats = ROUND_STATS.get(round_no, {})
    points = ROUND_POINTS.get(round_no, {})

    if not stats:
        print(f"No statistics available for Round {round_no}")
        return

    print(f"\n========== ROUND {round_no} STATISTICS ==========")

    for player_id, player_stats in stats.items():
        print(f"\nPlayer ID: {player_id}")
        print("Statistics:", player_stats)
        print("Points:", points.get(player_id, 0))


# 8. Testing all functions
if __name__ == "__main__":

    print("========== POINTS ENGINE TESTING ==========")

    # Sample player statistics
    stats1 = {
        "runs": 50,
        "wickets": 2,
        "catches": 1,
        "run_outs": 0
    }

    stats2 = {
        "runs": 30,
        "wickets": 3,
        "catches": 2,
        "run_outs": 1
    }

    stats3 = {
        "runs": 80,
        "wickets": 1,
        "catches": 2,
        "run_outs": 0
    }

    # Test 1: Calculate points
    print("\n1. Calculate Points")
    print("Player 101:", calculate_points(stats1))

    # Test 2: Add round statistics
    print("\n2. Add Round Statistics")
    print("Player 101, Round 1:",
          add_round_stats(1, 101, stats1))

    print("Player 102, Round 1:",
          add_round_stats(1, 102, stats2))

    print("Player 101, Round 2:",
          add_round_stats(2, 101, stats3))

    # Test 3: Get available rounds
    print("\n3. Available Rounds")
    print(get_rounds())

    # Test 4: Get all player points in a round
    print("\n4. Round 1 Points")
    print(get_round_points(1))

    # Test 5: Get particular player points
    print("\n5. Player 101 Round 1 Points")
    print(get_player_round_points(1, 101))

    # Test 6: Get total player points
    print("\n6. Player 101 Total Points")
    print(get_player_total_points(101))

    # Test 7: Display complete round statistics
    print("\n7. Display Round Statistics")
    display_round_stats(1)

    # Test 8: Non-existing player
    print("\n8. Non-existing Player")
    print(get_player_round_points(1, 999))

    print("\n========== TESTING COMPLETED ==========")

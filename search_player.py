from pathlib import Path
import json


def load_all_players():
    """
    Load all players from every club file and return them
    as a dictionary keyed by chess_id.
    """

    players = {}

    # Read each club file in the clubs directory
    for club_file in Path("data/clubs").glob("*.json"):

        with open(club_file, "r") as fp:
            club_data = json.load(fp)

        # Add each player to the players dictionary
        for player in club_data["players"]:
            players[player["chess_id"]] = player

    return players


def search_by_chess_id(tournament):
    """
    Display available players and allow registration
    by entering a Chess ID.
    """

    players = load_all_players()

    if not players:
        print("No players available.")
        return

    print("\nAvailable Players")
    print("-----------------")

    for index, player in enumerate(
        players.values(),
        start=1
    ):
        print(
            f"{index}. {player['name']} "
            f"({player['chess_id']})"
        )

    chess_id = input(
        "\nEnter Chess ID (0 to cancel): "
    ).strip().upper()

    if chess_id == "0":
        return

    if chess_id in players:

        player = players[chess_id]

        print("\nPlayer Found")
        print("------------")
        print("Name:", player["name"])
        print("Chess ID:", player["chess_id"])
        print("Email:", player["email"])
        print("Birthday:", player["birthday"])

        choice = input(
            "\nRegister this player? (y/n): "
        )

        if choice.lower() == "y":
            tournament.register_player(
                player["chess_id"]
            )

    else:
        print("Player not found.")


def search_by_name(tournament):
    """
    Search for players by name and allow the user
    to register a selected player.
    """

    players = load_all_players()

    text = input(
        "Enter part of a name: "
    ).strip().lower()

    matches = []

    # Find all matching players
    for player in players.values():

        if text in player["name"].lower():
            matches.append(player)

    if matches:

        print("\nMatches")
        print("-------")

        # Display matching players
        for index, player in enumerate(
            matches,
            start=1
        ):
            print(
                f"{index}. "
                f"{player['name']} "
                f"({player['chess_id']})"
            )

        choice = input(
            "\nSelect player number "
            "(0 to cancel): "
        ).strip()

        # Allow the user to cancel
        if choice == "0":
            return

        # Check for empty or non-numeric input
        if not choice.isdigit():
            print("Invalid selection. Please enter a number.")
            return

        # Convert the selection to an integer
        player_number = int(choice)

        # Check that the number is within the available matches
        if player_number < 1 or player_number > len(matches):
            print("Invalid player number.")
            return

        # Retrieve the selected player
        selected_player = matches[player_number - 1]

        print(
            f"\nSelected: "
            f"{selected_player['name']} "
            f"({selected_player['chess_id']})"
        )

        register = input(
            "\nRegister this player? (y/n): "
        ).lower()

        if register == "y":

            tournament.register_player(
                selected_player["chess_id"]
            )

    else:
        print("No players found.")


def view_all_players(players):
    """
    Display all available players.
    """

    print("\nAll Players")
    print("-----------")

    for player in players.values():

        print(
            f"{player['name']} "
            f"({player['chess_id']})"
        )

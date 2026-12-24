from datetime import datetime
import json
import os

from search_player import load_all_players


class Tournament:
    """
    Represents a chess tournament and manages players,
    rounds, standings, results, and file storage.
    """

    def __init__(
        self,
        name,
        venue,
        start_date,
        end_date,
        number_of_rounds,
        filepath
    ):
        # Tournament information
        self.name = name
        self.venue = venue
        self.start_date = start_date
        self.end_date = end_date

        # Tournament progress
        self.number_of_rounds = number_of_rounds
        self.current_round = 0
        self.completed = False

        # Tournament data
        self.players = []
        self.rounds = []

        # JSON file location
        self.filepath = filepath

    # Validate tournament information before creation
    def validate(self):
        errors = []

        if not self.name.strip():
            errors.append("Tournament name is required.")

        if not self.venue.strip():
            errors.append("Venue is required.")

        try:
            start_date = datetime.strptime(
                self.start_date,
                "%m-%d-%Y"
            )

            end_date = datetime.strptime(
                self.end_date,
                "%m-%d-%Y"
            )

            if end_date < start_date:
                errors.append(
                    "End date must be after start date."
                )

        except ValueError:
            errors.append("Invalid date format.")

        if self.number_of_rounds < 1:
            errors.append(
                "Number of rounds must be greater than zero."
            )

        return errors

    # String representation of a tournament
    def __str__(self):
        return (
            f"{self.name} "
            f"({self.start_date} - {self.end_date})"
        )

    # Display tournament information and players
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Venue: {self.venue}")
        print(f"Start Date <mm-dd-yyyy>: {self.start_date}")
        print(f"End Date <mm-dd-yyyy>: {self.end_date}")
        print(f"Rounds: {self.number_of_rounds}")
        print(f"Current Round: {self.current_round}")
        print(f"Completed: {self.completed}")

        print("Players:")

        players = load_all_players()

        for chess_id in self.players:

            if chess_id in players:
                player_name = players[chess_id]["name"]

                print(f" - {player_name} ({chess_id})")

            else:
                print(f" - Unknown Player ({chess_id})")

    # Display matches for a specific round
    def display_round(self, round_number):

        for match in self.rounds[round_number - 1]:
            print(
                match["players"][0],
                "vs",
                match["players"][1],
                "Winner:",
                match["winner"]
            )

    # Display every round and match in the tournament
    def display_all_rounds(self):

        for round_number, round_matches in enumerate(
            self.rounds,
            start=1
        ):
            print(f"\nRound {round_number}")

            for match in round_matches:
                print(
                    match["players"][0],
                    "vs",
                    match["players"][1],
                    "Winner:",
                    match["winner"]
                )

    # Generate a complete tournament report
    def generate_report(self):

        print("\nTournament Report")
        print("-----------------")

        self.display_info()

        print("\nFinal Standings")

        players = load_all_players()

        for position, (chess_id, score) in enumerate(
            self.get_standings(),
            start=1
        ):
            player_name = players.get(
                chess_id, {}
            ).get("name", "Unknown Player")

            print(
                f"{position}. {player_name} "
                f"({chess_id}) - {score}"
            )

        print("\nAll Rounds")
        self.display_all_rounds()

    # Calculate player scores from completed matches
    def calculate_scores(self):

        scores = {}

        for player in self.players:
            scores[player] = 0

        for round_matches in self.rounds:

            for match in round_matches:

                player1 = match["players"][0]
                player2 = match["players"][1]

                if "score1" in match and "score2" in match:

                    scores[player1] += match["score1"]
                    scores[player2] += match["score2"]

                else:

                    if match["winner"] is None:
                        scores[player1] += 0.5
                        scores[player2] += 0.5
                    else:
                        scores[match["winner"]] += 1

        return scores

    # Return players sorted by score
    def get_standings(self):

        scores = self.calculate_scores()

        standings = sorted(
            scores.items(),
            key=lambda item: item[1],
            reverse=True
        )

        return standings

    # Mark the tournament as completed and rename the file
    def mark_completed(self):

        self.completed = True

        if "-in-progress.json" in self.filepath:

            new_path = self.filepath.replace(
                "-in-progress.json",
                "-completed.json"
            )

            os.rename(self.filepath, new_path)
            self.filepath = new_path

        self.save()

    # Check whether all matches in the current round
    # are complete and whether the tournament is finished
    def check_completed(self):

        current_matches = self.rounds[
            self.current_round - 1
        ]

        for match in current_matches:

            if not match["completed"]:
                return

        if self.current_round == self.number_of_rounds:
            self.mark_completed()

    # Check whether two players have already played
    def has_played(self, player1, player2):

        for rnd in self.rounds:

            for match in rnd:

                p1, p2 = match["players"]

                if (
                    (p1 == player1 and p2 == player2)
                    or
                    (p1 == player2 and p2 == player1)
                ):
                    return True

        return False

    # Create pairings for the next round
    # using tournament standings
    def advance_round(self):

        # Tournament is already complete
        if self.current_round >= self.number_of_rounds:
            self.mark_completed()
            return False

        # Players must be registered first
        if len(self.players) == 0:
            print(
                "Cannot start tournament. "
                "No players are registered."
            )
            return False

        # Get players sorted by score
        standings = self.get_standings()

        sorted_players = []

        for player_id, score in standings:
            sorted_players.append(player_id)

        # Bye handling not yet implemented
        if len(sorted_players) % 2 != 0:
            print(
                "Odd number of players. "
                "Bye handling not implemented."
            )
            return False

        new_round = []
        remaining = sorted_players[:]

        # Create pairings while avoiding repeat matches
        while len(remaining) >= 2:

            player1 = remaining.pop(0)
            opponent_index = None

            for i, player2 in enumerate(remaining):

                if not self.has_played(
                    player1,
                    player2
                ):
                    opponent_index = i
                    break

            # If everyone has already played,
            # use the first available player
            if opponent_index is None:
                opponent_index = 0

            player2 = remaining.pop(opponent_index)

            match = {
                "players": [player1, player2],
                "completed": False,
                "winner": None,
                "score1": 0,
                "score2": 0
            }

            new_round.append(match)

        self.rounds.append(new_round)
        self.current_round = len(self.rounds)

        self.save()

        return True

    # Register a player before the tournament begins
    def register_player(self, chess_id):

        if self.completed:
            print(
                "Cannot register players. "
                "Tournament has ended."
            )
            return

        if len(self.rounds) > 0:
            print(
                "Cannot register players. "
                "Tournament already in progress."
            )
            return

        if chess_id not in self.players:

            self.players.append(chess_id)

            self.save()

            print(f"{chess_id} registered.")

        else:
            print(
                f"{chess_id} is already registered."
            )

    # Enter the result of a match
    def enter_match_result(self):

        if not self.rounds:
            print("No rounds have been created yet.")
            return

        current_round = self.rounds[
            self.current_round - 1
        ]

        # Display available matches
        players = load_all_players()

        for i, match in enumerate(
            current_round,
            start=1
        ):
            player1 = match["players"][0]
            player2 = match["players"][1]

            name1 = players.get(
                player1, {}
            ).get("name", "Unknown Player")

            name2 = players.get(
                player2, {}
            ).get("name", "Unknown Player")

            print(
                f"{i}. {name1} ({player1}) vs "
                f"{name2} ({player2})"
            )

        # Select match
        selection = input("Select match: ")

        if not selection:
            print("No match selected.")
            return

        match_number = int(selection) - 1

        if match_number < 0 or match_number >= len(current_round):
            print("Invalid match selection.")
            return

        match = current_round[match_number]

        # Enter match result
        print("\n1. Player 1 Wins")
        print("2. Player 2 Wins")
        print("3. Tie")

        choice = input("Choice: ")

        if choice == "1":

            match["winner"] = match["players"][0]
            match["score1"] = 1
            match["score2"] = 0

        elif choice == "2":

            match["winner"] = match["players"][1]
            match["score1"] = 0
            match["score2"] = 1

        elif choice == "3":

            match["winner"] = None
            match["score1"] = 0.5
            match["score2"] = 0.5

        match["completed"] = True

        # Check completion status
        self.check_completed()

        self.save()

    # Save tournament data to a JSON file
    def save(self):

        # Load player information from club files
        all_players = load_all_players()

        # Create a dictionary of player names
        player_names = {}

        for chess_id in self.players:

            if chess_id in all_players:
                player_names[chess_id] = all_players[chess_id]["name"]

            else:
                player_names[chess_id] = "Unknown Player"

        # Prepare tournament data
        data = {
            "name": self.name,
            "dates": {
                "from": self.start_date,
                "to": self.end_date
            },
            "venue": self.venue,
            "number_of_rounds": self.number_of_rounds,
            "current_round": self.current_round,
            "completed": self.completed,
            "players": self.players,
            "player_names": player_names,
            "rounds": self.rounds
        }

        with open(self.filepath, "w") as fp:
            json.dump(data, fp, indent=4)

    # Load a tournament from a JSON file
    @classmethod
    def load(cls, filepath):

        with open(filepath, "r") as fp:
            data = json.load(fp)

        tournament = cls(
            data["name"],
            data["venue"],
            data["dates"]["from"],
            data["dates"]["to"],
            data["number_of_rounds"],
            filepath
        )

        tournament.current_round = data["current_round"]
        tournament.completed = data["completed"]
        tournament.players = data["players"]
        tournament.rounds = data.get("rounds", [])

        return tournament

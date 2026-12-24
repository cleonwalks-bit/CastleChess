import os

# Tournament model
from models.tournament import Tournament

# Player search and registration functions
from search_player import search_by_name, search_by_chess_id


def display_menu(tournament=None):
    """
    Display the main tournament menu.
    If a tournament is loaded, show its name and round information.
    """

    print("\nTournament Menu")

    if tournament:
        print(f"Current Tournament: {tournament.name}")
        print(
            f"Round: {tournament.current_round}/"
            f"{tournament.number_of_rounds}"
        )
    else:
        print("Current Tournament: None")

    print("1. Create Tournament")
    print("2. Open Tournament")
    print("3. Close Tournament")
    print("4. View Tournament")
    print("5. Register Player")
    print("6. Enter Match Result")
    print("7. Advance To Next Round")
    print("8. Generate Report")
    print("0. Exit")


def open_tournament():
    """
    Display available tournament files and load
    the selected tournament into memory.
    """

    tournament_dir = "data/tournaments"
    files = []

    # Find valid tournament files
    for f in os.listdir(tournament_dir):
        if (
            f.endswith("-in-progress.json")
            or f.endswith("-completed.json")
        ):
            if f not in ["in-progress.json", "completed.json"]:
                files.append(f)

    if not files:
        print("No tournaments found.")
        return None

    print("\nAvailable Tournaments:")

    # Display tournament list
    for i, file in enumerate(files, start=1):
        print(f"{i}. {file}")

    choice = input("Select tournament: ")

    if not choice:
        print("No tournament selected.")
        return None

    try:
        choice = int(choice)
    except ValueError:
        print("Please enter a valid number.")
        return None

    if choice < 1 or choice > len(files):
        print("Invalid selection.")
        return None

    filename = files[choice - 1]
    path = os.path.join(tournament_dir, filename)

    # Load tournament from file
    tournament = Tournament.load(path)

    print(f"\nOpened tournament: {tournament.name}")

    return tournament


# Currently opened tournament
tournament = None


# Main program loop
while True:

    display_menu(tournament)

    choice = input("Choice: ")

    # Create Tournament
    if choice == "1":

        name = input("Tournament Name: ")
        venue = input("Venue: ")
        start_date = input("Start Date <mm-dd-yyyy>: ")
        end_date = input("End Date <mm-dd-yyyy>: ")

        while True:
            try:
                number_of_rounds = int(input("Number of Rounds: "))

                if number_of_rounds > 0:
                    break

                print("Number of rounds must be greater than zero.")

            except ValueError:
                print("Please enter a valid whole number.")

        # Prevent duplicate tournament names
        in_progress_file = (
            f"data/tournaments/"
            f"{name.lower().replace(' ', '_')}"
            f"-in-progress.json"
        )

        completed_file = (
            f"data/tournaments/"
            f"{name.lower().replace(' ', '_')}"
            f"-completed.json"
        )

        if os.path.exists(in_progress_file):
            print(
                "A tournament with this name "
                "is already in progress."
            )
            continue

        if os.path.exists(completed_file):
            print(
                "A completed tournament with this name "
                "already exists."
            )
            continue

        filepath = (
            f"data/tournaments/"
            f"{name.lower().replace(' ', '-')}"
            f"-in-progress.json"
        )

        # Create a new tournament object
        new_tournament = Tournament(
            name,
            venue,
            start_date,
            end_date,
            number_of_rounds,
            filepath
        )

        # Validate tournament data
        errors = new_tournament.validate()

        if errors:
            print("\nValidation Errors:")

            for error in errors:
                print(f"- {error}")

        else:
            new_tournament.save()
            print("Tournament created")

    # Open Tournament
    elif choice == "2":
        tournament = open_tournament()

    # Close Tournament
    elif choice == "3":
        if not tournament:
            print("There is no open tournament to close.")
            continue
        tournament = None
        print("Tournament closed.")

    # View Tournament Information
    elif choice == "4":
        if not tournament:
            print("Please open a tournament first.")
            continue

        tournament.display_info()

    # Register Players
    elif choice == "5":

        if not tournament:
            print("Please open a tournament first.")
            continue
        while True:

            print("1. Register Player by Name")
            print("2. Register Player by Chess ID")
            print("0. Exit")

            choice_reg = input("Choice: ")

            if choice_reg == "1":
                search_by_name(tournament)

            elif choice_reg == "2":
                search_by_chess_id(tournament)

            # Return to the main menu
            elif choice_reg == "0":
                break

            else:
                print("Invalid choice.")

    # Enter Match Results
    elif choice == "6":

        if not tournament:
            print("Please open a tournament first.")
            continue

        tournament.enter_match_result()

    # Advance To Next Round
    elif choice == "7":

        if not tournament:
            print("Please open a tournament first.")
            continue

        # Create the first round
        if not tournament.rounds:

            tournament.advance_round()
            tournament.save()

        else:

            current_matches = (
                tournament.rounds[
                    tournament.current_round - 1
                ]
            )

            # Ensure all matches are completed
            # before advancing
            for match in current_matches:

                if not match["completed"]:
                    print(
                        "All matches must be completed "
                        "before advancing."
                    )
                    break

            else:

                if tournament.advance_round():

                    tournament.save()

                    print(
                        "Advanced to Round",
                        tournament.current_round
                    )

                else:

                    print(
                        "Tournament has already reached "
                        "the final round."
                    )

    # Generate Tournament Report
    elif choice == "8":

        if not tournament:
            print("Please open a tournament first.")
            continue

        tournament.generate_report()

    # Exit Program
    elif choice == "0":
        break

    else:
        print("Invalid choice.")

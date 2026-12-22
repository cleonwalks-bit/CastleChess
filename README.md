Starter Code - OpenClassrooms WPS | P3

This repository contains the work that has been done so far on the chess tournament program.

Data files

There are data files provided:

- JSON files for the chess clubs of Springfield and Cornville
- JSON files for two tournaments: one completed, and one in progress
- JSON files used to store tournament data created through the application

Models

This package contains the models already defined by the application:

* Player is a class that represents a chess player
* Club is a class that represents a chess club (including Players)
* ClubManager is a manager class that allows management of all clubs (and creation of new clubs)
* Tournament is a class that represents a chess tournament

Tournament Management

The application now includes tournament management functionality.

Users can:

* Create tournaments
* Open tournaments
* Close tournaments
* View tournament information
* Register players
* Enter match results
* Advance tournament rounds
* Generate tournament reports
* View tournament standings

Tournament Files

Tournament data is stored in JSON format.

Active tournaments are saved using the following format:

- tournament-name-in-progress.json

Completed tournaments are automatically renamed to:

- tournament-name-completed.json

Tournament Features

The tournament system supports:

* Player registration by name
* Player registration by Chess ID
* Prevention of duplicate player registration
* Round pairing generation
* Prevention of repeat pairings when possible
* Match result entry
* Win, loss, and tie scoring
* Automatic standings calculation
* Tournament completion tracking
* Tournament persistence through JSON files

Tournament Programs

The tournament functionality is implemented through the following files:

* tournament.py
* search_player.py
* view_tournament.py

Screens

This package contains classes that are used by the application to display information from the models on the screen.

Each screen returns a Command instance (the action to be carried out).

Commands

This package contains "commands" - instances of classes that are used to perform operations from the program.

Commands follow a template pattern. They must define the execute method.

When executed, a command returns a context.

Main Application

The original application is controlled by manage_clubs.py. Based on the current Context instance, it instantiates the screens and runs them. The command returned by the screen is then executed to obtain the next context.

The tournament management application is controlled by view_tournament.py.

Tournament Menu

1. Create Tournament
2. Open Tournament
3. Close Tournament
4. View Tournament
5. Register Player
6. Enter Match Result
7. Advance To Next Round
8. Generate Report
0. Exit

Tournament Workflow

1. Create a tournament.
2. Open the tournament.
3. Register players.
4. Advance to the first round.
5. Enter match results.
6. Advance through each tournament round.
7. Generate reports and standings.
8. Complete the tournament.

The main application is an infinite loop and stops when the user chooses to exit the program.

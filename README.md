Chess Club Tournament Manager
Overview
This application was developed as part of the OpenClassrooms Application Developer Skills Bootcamp.

The Chess Club Tournament Manager is a console-based Python application that allows a chess club to manage players and organize chess tournaments. Data is stored in JSON files so that tournaments, clubs, and player information can be saved and reopened later.

The application supports:

Creating and managing chess clubs
Creating tournaments
Opening existing tournaments
Registering players in tournaments
Entering match results
Advancing tournament rounds
Tracking scores and standings
Generating reports
Saving and loading tournament data
Installing the Application
Python 3 must be installed on the computer before running the application.

To install the project dependencies, open a command prompt in the project directory and run:

pip install -r requirements.txt
Running the Application
Open a command prompt in the project directory.

Start the application using:

python view_tournament.py
The main menu will be displayed.

From the menu you can:

Create a tournament
Open an existing tournament
View tournament information
Register players
Enter match results
Advance to the next round
Generate reports
Exit the application
Creating a Tournament
Select option 1 from the Tournament Menu.

You will be prompted to enter:

Tournament name
Venue
Start date
End date
Once created, the tournament is automatically saved in the data/tournaments directory.

Opening a Tournament
Select option 2 from the Tournament Menu.

A list of available tournaments will be displayed.

Choose the tournament you would like to open by entering its number.

Registering Players
A tournament must be opened before players can be registered.

Select option 4 from the Tournament Menu.

Players may be searched and registered using:

Player name
Chess ID
Registered players are added to the current tournament.

Playing Tournament Rounds
Once enough players have been registered, select:

6. Advance To Next Round
The first round will be generated automatically.

Players are paired and matches are created.

Entering Match Results
Select:

5. Enter Match Result
Choose a match and enter the results.

Supported results include:

Player 1 wins
Player 2 wins
Draw
After all results for the current round have been entered, the next round can be generated.

Completing a Tournament
Continue entering match results and advancing rounds until all tournament rounds have been completed.

Once the final round is completed:

The tournament is marked as completed.
Tournament data is saved automatically.
The tournament remains available for future viewing and reporting.
Data Storage
Application data is stored as JSON files.

The following directories contain the application data:

data/clubs
data/players
data/tournaments
The application automatically saves changes as data is entered.

Generating a Flake8 Report
To verify the project meets coding standards, run:

python -m flake8 --max-line-length=119
If no output is returned, the project contains no Flake8 violations.

To generate an HTML report, run:

python -m flake8 --max-line-length=119 --format=html --htmldir=flake8_report
This creates a folder named:

flake8_report
The report can be opened by opening:

flake8_report/index.html
A successful report should display:

✓ All good!
No flake8 errors found in 26 files scanned.
Author
Cleon Walker

OpenClassrooms Application Developer Skills Bootcamp

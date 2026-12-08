# Rion Shionyu
# Level 14 Hockey Team Statistics

import requests
from bs4 import BeautifulSoup
import pandas as pd


# Create a class for each team and season
class TeamSeason:
    def __init__(self, name, year, wins, losses, ot_losses,
                 win_percentage, goals_for, goals_against):
        self.name = name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.ot_losses = ot_losses
        self.win_percentage = win_percentage
        self.goals_for = goals_for
        self.goals_against = goals_against

    # Calculate goal differential
    def goal_differential(self):
        return self.goals_for - self.goals_against

    # Check if the team had a winning record
    def winning_record(self):
        return self.win_percentage > 0.5

    # Convert the object into a dictionary
    def to_dictionary(self):
        return {
            "Team Name": self.name,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "Overtime Losses": self.ot_losses,
            "Win Percentage": self.win_percentage,
            "Goals For": self.goals_for,
            "Goals Against": self.goals_against,
            "Goal Differential": self.goal_differential(),
            "Winning Record": self.winning_record()
        }


# Collect hockey statistics from the website
def collect_data():
    teams = []
    page = 1

    while True:
        url = "https://www.scrapethissite.com/pages/forms/"
        response = requests.get(url, params={"page_num": page}, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        table = soup.find("table")
        rows = table.find_all("tr", class_="team")

        if not rows:
            break

        print("Collecting page", page)

        # Collect information from each row
        for row in rows:
            cells = row.find_all("td")

            name = cells[0].text.strip()
            year = int(cells[1].text.strip())
            wins = int(cells[2].text.strip())
            losses = int(cells[3].text.strip())

            ot_losses = cells[4].text.strip()

            if ot_losses == "":
                ot_losses = None
            else:
                ot_losses = int(ot_losses)

            win_percentage = float(cells[5].text.strip())
            goals_for = int(cells[6].text.strip())
            goals_against = int(cells[7].text.strip())

            team = TeamSeason(name, year, wins, losses,
                              ot_losses, win_percentage,
                              goals_for, goals_against)

            teams.append(team)

        # Find the last page
        pagination = soup.find("ul", class_="pagination")
        page_numbers = []

        for link in pagination.find_all("a"):
            if link.text.strip().isdigit():
                page_numbers.append(int(link.text.strip()))

        if page >= max(page_numbers):
            break

        page += 1

    return teams


# Collect all team records
print("HOCKEY TEAM STATISTICS")

teams = collect_data()

# Find teams with winning records
winning_teams = []

for team in teams:
    if team.winning_record():
        winning_teams.append(team)

# Find the best team-seasons
most_wins = max(teams, key=lambda team: team.wins)
highest_percentage = max(teams, key=lambda team: team.win_percentage)
best_differential = max(teams, key=lambda team: team.goal_differential())

# Convert objects into dictionaries
team_data = []

for team in teams:
    team_data.append(team.to_dictionary())

# Create a DataFrame and save the CSV file
df = pd.DataFrame(team_data)
df.to_csv("hockey_team_statistics.csv", index=False)

# Display the summary
print("\nHOCKEY STATISTICS SUMMARY")
print("Records collected:", len(teams))
print("Winning records:", len(winning_teams))

print("\nMost wins:")
print(most_wins.name, most_wins.year, "-", most_wins.wins)

print("\nHighest win percentage:")
print(highest_percentage.name, highest_percentage.year,
      "-", highest_percentage.win_percentage)

print("\nGreatest goal differential:")
print(best_differential.name, best_differential.year,
      "-", best_differential.goal_differential())

print("\nSaved as hockey_team_statistics.csv")
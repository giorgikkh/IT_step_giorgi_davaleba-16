class FootballTeam:
    def __init__(self, team_name, coach):
        self.team_name = team_name
        self.coach = coach
        self.players = []

    def find_player(self, number):
        for player in self.players:
            if player["number"] == number:
                return player
        return None

    def add_player(self, name, position, number, age, nationality):
        if self.find_player(number):
            print(f"Number {number} is already taken.")
            return
        self.players.append({
            "name": name,
            "position": position,
            "number": number,
            "age": age,
            "nationality": nationality,
        })

    def remove_player(self, number):
        player = self.find_player(number)
        if player:
            self.players.remove(player)
        else:
            print("Player not found.")

    def update_player(self, number, **info):
        player = self.find_player(number)
        if not player:
            print("Player not found.")
            return
        new_number = info.get("number", number)
        if new_number != number and self.find_player(new_number):
            print(f"Number {new_number} is already taken.")
            return
        player.update(info)

    def show_team(self):
        print(f"Club: {self.team_name}")
        print(f"Coach: {self.coach}")
        print("Players:")
        for player in self.players:
            print(f"  {player['number']}. {player['name']} ({player['position']})")

    def show_player(self, number):
        player = self.find_player(number)
        if not player:
            print("Player not found.")
            return
        for key, value in player.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    team = FootballTeam("Dinamo Tbilisi", "Example Coach")
    team.add_player("Giorgi", "Forward", 9, 22, "Georgian")
    team.add_player("Luka", "Goalkeeper", 1, 27, "Georgian")

    team.update_player(9, goal=1)
    team.show_player(9)

    team.remove_player(1)
    team.show_team()

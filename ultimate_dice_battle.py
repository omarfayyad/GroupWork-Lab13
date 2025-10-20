import random

class Player:
    def __init__(self, name, email, country):
        self.name = name
        self.email = email
        self.country = country
        self.wins = 0
        self.rolls = []
        self.total_score = 0
        self.best_roll = 0

    def add_roll(self, roll):
        self.rolls.append(roll)
        self.total_score += roll
        if roll > self.best_roll:
            self.best_roll = roll

class Dice:
    @staticmethod
    def roll():
        return random.randint(1, 6)

class Game:
    def __init__(self, players, winning_score=3):
        self.players = players
        self.rounds = 0
        self.winning_score = winning_score
        self.gameover = False

    def play_round(self):
        self.rounds += 1
        print(f"\n=== Round {self.rounds} ===")
        current_rolls = []
        for player in self.players:
            input(f"{player.name}, press ENTER to roll the dice...")
            roll = Dice.roll()
            player.add_roll(roll)
            current_rolls.append(roll)
            print(f"{player.name} rolled: {roll}")
        max_roll = max(current_rolls)
        winners = [player for player in self.players if player.rolls[-1] == max_roll]
        for winner in winners:
            winner.wins += 1
        print(f"Winners of this round: {[winner.name for winner in winners]}")
        self.check_winner()

    def check_winner(self):
        champions = [player for player in self.players if player.wins >= self.winning_score]
        if champions:
            self.gameover = True
            print(f"\nCHAMPION{'S' if len(champions) > 1 else ''}: {', '.join([champion.name for champion in champions])}")
            print("THE BATTLE IS OVER!")

    def save_results(self, filename):
        with open(filename, "w") as file:
            file.write("Player Information:\n")
            for player in self.players:
                file.write(
                    f"Name: {player.name}\n"
                    f"Email: {player.email}\n"
                    f"Country: {player.country}\n"
                    f"Wins: {player.wins}\n"
                    f"Best Roll: {player.best_roll}\n"
                    f"Total Score: {player.total_score}\n\n"
                )
            file.write("\nGame rounds:\n")
            for r in range(self.rounds):
                rolls_str = ", ".join(f"{player.name} rolled {player.rolls[r]}" for player in self.players)
                file.write(f"Round {r+1}: {rolls_str}\n")
        print(f"\nGame completed after {self.rounds} rounds!")
        print(f"Results saved to {filename}!")

def main():
    num_players = int(input("How many players? "))
    players = []
    for i in range(num_players):
        print(f"\n--- Player {i+1} ---")
        name = input("What is your name? ")
        email = input("What is your e-mail? ")
        country = input("What is your country? ")
        players.append(Player(name, email, country))
    game = Game(players)
    while not game.gameover:
        game.play_round()
    filename = input("\nEnter the filename to save the results: ")
    game.save_results(filename)

if __name__ == "__main__":
    main()

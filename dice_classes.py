import random
import pandas as pd
from abc import ABC, abstractmethod
from typing import List, Dict

# Abstract base class for all dice types
class Dice(ABC):
    def __init__(self, sides: int = 6):
        self.sides = sides
    
    @abstractmethod
    def roll(self) -> int:
        pass
    
    def __str__(self):
        return f"{self.__class__.__name__}({self.sides} sides)"

# Concrete dice classes
class StandardDice(Dice):
    def roll(self) -> int:
        return random.randint(1, self.sides)

class LoadedDice(Dice):
    def __init__(self, sides: int = 6, loaded_number: int = 6, advantage: float = 0.3):
        super().__init__(sides)
        self.loaded_number = loaded_number
        self.advantage = advantage
    
    def roll(self) -> int:
        if random.random() < self.advantage:
            return self.loaded_number
        return random.randint(1, self.sides)

# Player class
class Player:
    def __init__(self, name: str, dice: Dice = None):
        self.name = name
        self.dice = dice if dice else StandardDice()
        self.score = 0
        self.wins = 0
    
    def roll_dice(self) -> int:
        return self.dice.roll()
    
    def add_win(self):
        self.wins += 1
    
    def __str__(self):
        return f"Player {self.name} (Score: {self.score}, Wins: {self.wins})"

# Game class to manage the battle
class BattleOfDices:
    def __init__(self):
        self.players: List[Player] = []
        self.rounds = []
        self.current_round = 0
    
    def add_player(self, player: Player):
        self.players.append(player)
    
    def play_round(self) -> Dict:
        self.current_round += 1
        round_results = {"Round": self.current_round}
        
        # All players roll their dice
        for player in self.players:
            roll = player.roll_dice()
            player.score += roll
            round_results[player.name] = roll
        
        self.rounds.append(round_results)
        return round_results
    
    def determine_winner(self) -> Player:
        max_score = max(player.score for player in self.players)
        winners = [player for player in self.players if player.score == max_score]
        
        if len(winners) == 1:
            winners[0].add_win()
            return winners[0]
        else:
            # Tie - no winner this round
            return None
    
    def save_results(self, filename: str = "ultimate_battle_results.txt"):
        with open(filename, "w") as f:
            for round_data in self.rounds:
                round_num = round_data["Round"]
                rolls = []
                for player in self.players:
                    if player.name in round_data:
                        rolls.append(f"{player.name} rolled {round_data[player.name]}")
                f.write(f"Round {round_num}: {', '.join(rolls)}\n")
    
    def display_stats(self):
        print("\n=== GAME STATISTICS ===")
        for player in self.players:
            print(player)
        
        if self.rounds:
            df = pd.DataFrame(self.rounds)
            print(f"\nTotal rounds played: {len(self.rounds)}")
            print("Average rolls per player:")
            for player in self.players:
                avg_roll = df[player.name].mean()
                print(f"  {player.name}: {avg_roll:.2f}")
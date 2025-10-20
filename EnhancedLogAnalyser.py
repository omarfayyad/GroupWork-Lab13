import pandas as pd

class LogAnalyser:
    def __init__(self):
        self.data = []
        self.player_names = []
        self.df = pd.DataFrame()

    def load_bod_file(self, filename):
        with open(filename, "r") as f:
            lines = f.readlines()
        for line in lines:
            # Example line: "Round 1: a rolled 1, b rolled 2, c rolled 3"
            if not line.strip().startswith("Round"):
                continue  # skip non-round lines
            try:
                round_part, rolls_part = line.strip().split(":", 1)
            except ValueError:
                continue  # skip malformed lines
            rolls_dict = {}
            for part in rolls_part.split(","):
                part = part.strip()  # remove spaces
                if " rolled " in part:
                    name, _, roll = part.partition(" rolled ")
                    rolls_dict[name] = int(roll)
                    if name not in self.player_names:
                        self.player_names.append(name)
            self.data.append(rolls_dict)
        # Convert list of dicts to DataFrame
        self.df = pd.DataFrame(self.data, columns=self.player_names)
        self.df.index += 1  # rounds starting from 1
        self.df.index.name = "Round"

    def summary(self):
        print("\n--- DataFrame Head (first 5 rounds) ---")
        print(self.df.head())
        print("\n--- DataFrame Info ---")
        print(self.df.info())
        print("\n--- DataFrame Description ---")
        print(self.df.describe())
        print("\n--- DataFrame Shape ---")
        print(self.df.shape)

    def player_totals(self):
        print("\n--- Total Score Per Player ---")
        print(self.df.sum())

    def player_best_rolls(self):
        print("\n--- Best Roll Per Player ---")
        print(self.df.max())

if __name__ == "__main__":
    # 1. Create an object of the class LogAnalyser
    mylog = LogAnalyser()
    # 2. Call the method to load files passing "The file name" as parameter
    mylog.load_bod_file("") # <--- INSERT FILE NAME IN THE PARANTHESES
    # 3. Print the attribute df and summaries
    mylog.summary()
    mylog.player_totals()
    mylog.player_best_rolls()
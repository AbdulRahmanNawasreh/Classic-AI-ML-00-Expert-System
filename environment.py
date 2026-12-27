import sys
import time
import destlib as dst

SEASON_DATA = {
    "Winter": {
        "min_temp": 6.1,
        "max_temp": 14.6,
        "min_hour": 6.5,
        "max_hour": 14.0
    },
    "Spring": {
        "min_temp": 11.9,
        "max_temp": 23.1,
        "min_hour": 5.5,
        "max_hour": 14.5
    },
    "Summer": {
        "min_temp": 20.0,
        "max_temp": 31.5,
        "min_hour": 5.5,
        "max_hour": 15.0
    },
    "Autumn": {
        "min_temp": 15.2,
        "max_temp": 26.1,
        "min_hour": 6.0,
        "max_hour": 14.5
    }
}

class Season:
    def __init__(self, season):
        self.season = season
        self.avg_min_temp = None
        self.avg_max_temp = None
        self.avg_min_hour = None
        self.avg_max_hour = None

    def set_values(self):
        self.avg_min_temp = SEASON_DATA[self.season]["min_temp"]
        self.avg_max_temp = SEASON_DATA[self.season]["max_temp"]
        self.avg_min_hour = SEASON_DATA[self.season]["min_hour"]
        self.avg_max_hour = SEASON_DATA[self.season]["max_hour"]

        
def simulate(current_season):
    pass

def main(argv):
    if len(argv) != 2:
        print("Please enter one input only.")
        return 1
    current_season = argv[1].strip().capitalize()
    if current_season in list(SEASON_DATA.keys).append("fall"):
        print("Please enter a valid season name.")
        return 1
    simulate(current_season)
    return 0

if __name__ == "main":
    sys.exit(main(sys.argv))
    
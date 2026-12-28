import sys
import time
from typing import NamedTuple
from enum import Enum

class Season(NamedTuple):
        avg_min_temp: float
        avg_max_temp: float
        avg_min_hour: float
        avg_max_hour: float

class SeasonData(Enum):
     Winter = Season(6.1, 14.6, 6.5, 14.0)
     Spring = Season(11.9, 23.1, 5.5, 14.5)
     Summer = Season(20.0, 31.5, 5.5, 15.0)
     Autumn = Season(15.2, 26.1, 6.0, 14.5)
        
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
    s = Season(current_season, **SEASON_DATA[current_season])
    simulate(current_season)
    return 0

if __name__ == "main":
    sys.exit(main(sys.argv))
    
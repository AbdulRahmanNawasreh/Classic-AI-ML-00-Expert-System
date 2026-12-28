import sys
import time
import math
import copy
import random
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


def add_noise(y, season_data):
    upper_range = season_data.avg_max_temp - y
    lower_range = season_data.avg_min_temp - y
    y += random.uniform(max(lower_range, -0.25), min(upper_range, 0.25))
    return y


def simulate(current_season):
    if current_season == "Fall":
        current_season = "Autumn"
    current_season_data = SeasonData.__getitem__(current_season).value
    a = (current_season_data.avg_max_temp - current_season_data.avg_min_temp) / 2
    b = (2 * math.pi) / 24
    c = current_season_data.avg_max_hour - 6
    d = (current_season_data.avg_max_temp + current_season_data.avg_min_temp) / 2
    for x in range(24):
        y = a * (math.sin(b * (x - c))) + d
        y = add_noise(y, current_season_data)
        print(f"{y:.2f}", flush=True)
        time.sleep(1)


def main(argv):
    if len(argv) != 2:
        raise ValueError("Please enter one input only.")
    current_season = argv[1].strip().capitalize()
    seasons_list = copy.deepcopy(SeasonData._member_names_)
    seasons_list.append("Fall")
    if not current_season in seasons_list:
        raise ValueError("Please enter a valid season name.")
    simulate(current_season)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

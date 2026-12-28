import sys


def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False


def indoor_outdoor_balance(indoor_temp, outdoor_temp):
    if indoor_temp > outdoor_temp:
        indoor_temp -= min(0.25, indoor_temp - outdoor_temp)
    else:
        indoor_temp += min(0.25, outdoor_temp - indoor_temp)
    return indoor_temp


def set_action(stdin, upper_bound, lower_bound):
    indoor_temp = None
    for value in stdin:
        value = float(value.strip())
        if indoor_temp is None:
            indoor_temp = value
        if indoor_temp < lower_bound:
            action = "heating"
            indoor_temp += 0.5
        elif indoor_temp > upper_bound:
            action = "cooling"
            indoor_temp -= 0.5
        else:
            action = "nothing"
            indoor_temp = indoor_outdoor_balance(indoor_temp, value)
        print(f"{value:.2f} - {action} - {indoor_temp:.2f}", flush=True)


def main(argv):
    if len(argv) != 3:
        raise ValueError("Please enter two values only.")
    elif not ((is_number(argv[1])) and (is_number(argv[2]))):
        raise ValueError("Please enter valid temperature range values.")
    elif float(argv[1]) > float(argv[2]):
        raise ValueError("Please enter a correct temperature range")
    upper_bound = float(argv[2])
    lower_bound = float(argv[1])
    set_action(sys.stdin, upper_bound, lower_bound)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

import datetime
import logging

def analyze_heartbeat(filename):
    logging.basicConfig(filename="hb_test.log", filemode="w", format="%(levelname)s - %(message)s")

    with open(f"{filename}", "r") as file:
        lines = file.readlines()
        key = 'TSTFEED0300|7E3E|0400'
        filtered_log = []
        for line in lines:
            if key in line:
                filtered_log.append(line)

    times = []
    for log in filtered_log:
        start = log.find("Timestamp ") + len("Timestamp ")
        times.append(log[start:start + 8])

    diffs = []

    for i in range(len(times) - 1):
        current_time = datetime.datetime.strptime(times[i], "%H:%M:%S")
        next_time = datetime.datetime.strptime(times[i + 1], "%H:%M:%S")
        diff = current_time - next_time
        seconds = diff.total_seconds()
        diffs.append(seconds)

        if seconds > 31 and seconds < 33:
            logging.warning(f"{times[i]} - {seconds}")
        elif seconds >= 33:
            logging.error(f"{times[i]} - {seconds}")


if __name__ == "__main__":
    analyze_heartbeat("hblog.txt")

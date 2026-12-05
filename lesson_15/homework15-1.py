import csv


def remove_csv_duplicates(first_csv, second_csv, final_file):
    seen = set()
    result = []

    with open(first_csv, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 17:
                continue
            key = (row[0], row[15], row[16])
            if key in seen:
                continue

            seen.add(key)
            result.append(row)

    with open(second_csv, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 17:
                continue
            key = (row[0], row[15], row[16])
            if key in seen:
                continue

            seen.add(key)
            result.append(row)

    with open(final_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(result)


if __name__ == "__main__":
    remove_csv_duplicates("ideas_for_test/work_with_csv/r-m-c.csv",
                          "ideas_for_test/work_with_csv/random-michaels.csv",
                          "result_voloshyn.csv")
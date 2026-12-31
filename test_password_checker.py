import csv
from password_checker import check, load_common

common = load_common()

with open("test_passwords.csv", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    passed = 0
    total = 0

    for row in reader:
        password = row["password"]

        expected_label = row["label_with_example_scheme"]
        expected_score = int(row["score"])

        label, score, advice = check(password, common)

        total += 1

        if label == expected_label and score == expected_score:
            print(f"TEST {total}: PASS")
            passed += 1
        else:
            print(f"TEST {total}: FAIL")
            print("Expected:", expected_label, expected_score)
            print("Actual:", label, score)

    print(f"\nResults: {passed}/{total} tests passed")
# This script was mostly created with ChatGPT by OpenAI to make testing easier.
# It runs the test inputs automatically and saves the results to a CSV file.

import csv
import json
import os
import time

from src.dynamic_programming.main import dynamic_programming_partition


def main():
    # Run this script from the project's main folder.
    input_path = "tests/test_inputs/test_cases.json"
    output_path = "results/raw_data/dynamic_programming_results.csv"
    trials = 3

    with open(input_path, "r") as input_file:
        test_data = json.load(input_file)

    os.makedirs("results/raw_data", exist_ok=True)

    # Opening with "w" replaces results from the previous run.
    with open(output_path, "w", newline="") as output_file:
        writer = csv.writer(output_file)
        writer.writerow([
            "condition", "test_id", "element_count", "maximum_input_value",
            "input_sum", "trial", "group1", "group2", "group1_sum",
            "group2_sum", "difference", "assignments_checked", "time_ms"
        ])

        for condition in test_data["conditions"]:
            for case in condition["cases"]:
                numbers = case["numbers"]

                # Repeat each input to see variation in execution time.
                for trial in range(1, trials + 1):
                    start = time.perf_counter()
                    group1, group2, difference, checked = dynamic_programming_partition(numbers)
                    end = time.perf_counter()
                    time_ms = (end - start) * 1000

                    # Check the returned groups before saving the result.
                    if sorted(group1 + group2) != sorted(numbers):
                        raise ValueError("Incorrect groups for " + case["id"])
                    if difference != abs(sum(group1) - sum(group2)):
                        raise ValueError("Incorrect difference for " + case["id"])

                    writer.writerow([
                        condition["name"], case["id"], len(numbers),
                        max(numbers), sum(numbers), trial, group1, group2,
                        sum(group1), sum(group2), difference, checked, time_ms
                    ])
                    output_file.flush()

                    print(case["id"], "Trial:", trial,
                          "Difference:", difference,
                          "Time:", round(time_ms, 4), "ms")

    print("Results saved to:", output_path)


if __name__ == "__main__":
    main()


#ChatGPT was used to help implement and correct errors in the code.

import time


def dynamic_programming_partition(numbers):
    if not numbers:
        raise ValueError("Enter at least one number.")

    if any(not isinstance(x, int) or x <= 0 for x in numbers):
        raise ValueError("All numbers must be positive integers.")

    total = sum(numbers)
    target = total // 2

    reachable = {0: None}
    checked = 0

    for index, number in enumerate(numbers):
        for subtotal in list(reachable):
            checked += 1
            new_sum = subtotal + number

            if new_sum <= target and new_sum not in reachable:
                reachable[new_sum] = (subtotal, index)

        if target in reachable:
            break

    best_sum = max(reachable)
    selected = set()
    current = best_sum

    while current != 0:
        previous, index = reachable[current]
        selected.add(index)
        current = previous

    group1 = [x for i, x in enumerate(numbers) if i in selected]
    group2 = [x for i, x in enumerate(numbers) if i not in selected]

    difference = abs(sum(group1) - sum(group2))

    return group1, group2, difference, checked


def main():
    try:
        numbers = list(map(int, input(
            "Enter positive whole numbers separated by spaces: "
        ).split()))

        start = time.perf_counter()

        group1, group2, difference, checked = (
            dynamic_programming_partition(numbers)
        )

        elapsed = (time.perf_counter() - start) * 1000

    except ValueError as error:
        print("Error:", error)
        return

    print("Group 1:", group1)
    print("Group 2:", group2)
    print("Group 1 sum:", sum(group1))
    print("Group 2 sum:", sum(group2))
    print("Difference:", difference)
    print("States checked:", checked)
    print("Execution time:", elapsed, "milliseconds")


if __name__ == "__main__":
    main()

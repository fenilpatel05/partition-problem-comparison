import time

def brute_force_partition(numbers):
    n = len(numbers)

    if n == 0:
        raise ValueError("Enter at least one number.")

    # Limit the input because brute force becomes slow.
    if n > 22:
        raise ValueError("Use at most 22 numbers for brute force.")

    for number in numbers:
        if number <= 0:
            raise ValueError("All numbers must be positive.")

    best_difference = sum(numbers) + 1
    best_group1 = []
    best_group2 = []
    checked = 0

    # Each number has two choices, giving 2^n assignments.
    for assignment in range(2 ** n):
        group1 = []
        group2 = []
        sum1 = 0
        sum2 = 0
        choices = assignment

        for number in numbers:
            # Read the next binary choice: 0 or 1.
            if choices % 2 == 0:
                group1.append(number)
                sum1 = sum1 + number
            else:
                group2.append(number)
                sum2 = sum2 + number

            # Move to the next binary choice.
            choices = choices // 2

        difference = abs(sum1 - sum2)
        checked = checked + 1

        # Save the best grouping found so far.
        if difference < best_difference:
            best_difference = difference
            best_group1 = group1
            best_group2 = group2

        # An equal split cannot be improved.
        if best_difference == 0:
            break

    return best_group1, best_group2, best_difference, checked


def main():
    user_input = input(
        "Enter positive whole numbers separated by spaces: "
    )

    numbers = []

    try:
        for value in user_input.split():
            numbers.append(int(value))

        start = time.perf_counter()

        group1, group2, difference, checked = brute_force_partition(
            numbers
        )

        end = time.perf_counter()

    except ValueError as error:
        print("Error:", error)
        return

    execution_time = (end - start) * 1000

    print("Group 1:", group1)
    print("Group 2:", group2)
    print("Group 1 sum:", sum(group1))
    print("Group 2 sum:", sum(group2))
    print("Difference:", difference)
    print("Assignments checked:", checked)
    print("Execution time:", execution_time, "milliseconds")


if __name__ == "__main__":
    main()

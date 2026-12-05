import utils.readfile as rf
from collections import Counter
import argparse


def solution(numbers: list[int]):
    counter = Counter(numbers)
    top3 = counter.most_common(3)
    return top3[0][0] * top3[1][0] * top3[2][0]


def solution2(numbers: list[int]):
    counter = Counter(numbers)
    least_common = [None] * 3
    for num, count in counter.items():
        # iterate over list and pick largest count.
        largest = float("-inf")
        largest_idx = -1
        for i in range(3):
            if least_common[i] is None:
                largest_idx = i
                largest = float("inf")
                break

            if least_common[i][1] > largest:
                largest = least_common[i][1]
                largest_idx = i

        if count < largest:
            least_common[largest_idx] = (num, count)

    print(least_common)
    return least_common[0][0] * least_common[1][0] * least_common[2][0]


def main():
    argparser = argparse.ArgumentParser(
        description="Process a list of integers from a file."
    )
    argparser.add_argument(
        "file_path", type=str, help="Path to the input file containing integers."
    )
    args = argparser.parse_args()
    numbers = rf.parse_ints(args.file_path)
    result = solution(numbers)
    print(f"The product of the three most common ids is: {result}")
    result2 = solution2(numbers)
    print(f"The product of the counts of the three least common ids is: {result2}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3.14


from rich import print


class Solution:
    # Problem 128
    #
    # This solution uses O(N) time and O(N) space
    # The inner while loop only runs for numbers that start a new run
    def longestConsecutive(self, nums: list[int]) -> int:
        nums_set: set[int] = set(nums)

        longest_sequence: int = 0

        for n in nums_set:
            if n - 1 in nums_set:
                continue

            checked_number: int = n

            current_sequence: int = 1

            while checked_number + 1 in nums_set:
                checked_number += 1
                current_sequence += 1

            longest_sequence = max(current_sequence, longest_sequence)

        return longest_sequence
        


def normalize(groups):
    return sorted(sorted(group) for group in groups)


def main():
    test_cases = [
        # (arg1, ..., expected)
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 0, 1, 2], 3),
        ([], 0),
        ([5], 1),
        ([0], 1),
        ([1, 2], 2),
        ([1, 3], 1),
        ([1, 1, 1], 1),
        ([1, 2, 2, 3], 3),
        ([0, 0, 0, 1, 2, 3], 4),
        ([5, 5, 6, 6, 7, 7], 3),
        ([-1, 0, 1], 3),
        ([-3, -2, -1], 3),
        ([-5, -3, -1], 1),
        ([-2, -1, 0, 1, 2], 5),
        ([-1, 1], 1),
        ([1, 2, 3, 4, 5], 5),
        ([5, 4, 3, 2, 1], 5),
        ([3, 5, 1, 4, 2], 5),
        ([10, 20, 30, 40], 1),
        ([1, 2, 3, 10, 11], 3),
        ([1, 2, 10, 11, 12, 13], 4),
        ([1, 2, 3, 7, 8, 9], 3),
        ([1, 2, 4, 5, 6, 8], 3),
        ([10, 1, 11, 2, 12, 3, 13], 4),
        ([1, 2, 3, 5, 6, 7, 8], 4),
        ([1000000000, 999999999, 999999998], 3),
        ([-1000000000, -999999999, 1000000000], 2),
        ([-1000000000, 1000000000], 1)
    ]

    failed_tests = 0

    solution = Solution()

    for nums, expected in test_cases:
        actual = solution.longestConsecutive(nums)

        # actual = normalize(solution.groupAnagrams(strs))
        # expected = normalize(expected)

        if actual == expected:
            print(f"[green]PASS[/green] - {nums}, {actual}")
        else:
            print(f"[red]FAIL[/red] - {nums}, Expected: {expected}, Got: {actual}")

            failed_tests += 1


    if not failed_tests:
        print("[bold green]ALL PASS[/bold green]")
    else:
        print("[bold red]FAILED[/bold red]")


if __name__ == "__main__":
    main()

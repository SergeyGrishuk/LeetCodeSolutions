#!/usr/bin/env python3.14


from rich import print


class Solution:
    # Problem 169
    # Follow-up: Could you solve the problem in linear time and in O(1) space?
    #
    # This solution solves the problem in O(N) time and O(1) space
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        candidate = 0
        count = 0

        for n in nums:
            if count == 0:
                candidate = n

            if n == candidate:
                count += 1
            else:
                count -= 1

        return candidate


if __name__ == "__main__":
    test_cases = [
        # (nums, expected)
        ([3, 2, 3], 3),
        ([2, 2, 1, 1, 1, 2, 2], 2),
        ([1], 1),
        ([5, 5], 5),
        ([0, 0, 1], 0),
        ([-1, -1, 2], -1),
        ([-1, 1, -1, 1, -1], -1),
        ([-7, -7, -7, -3, -3], -7),
        ([4, 4, 4, 1, 2], 4),
        ([1, 2, 4, 4, 4], 4),
        ([1, 4, 4, 4, 2], 4),
        ([4, 1, 4, 2, 4], 4),
        ([6, 5, 5], 5),
        ([1, 1, 2, 2, 2], 2),
        ([1, 2, 3, 3, 3, 3], 3),
        ([8, 9, 8, 9, 8, 9, 8], 8),
        ([7, 1, 7, 2, 7, 3, 7, 4, 7], 7),
        ([9, 9, 9, 9, 9], 9),
        ([1000000000, 1000000000, -1000000000], 1000000000),
        ([-1000000000, 1000000000, -1000000000], -1000000000)
    ]

    failed_tests = 0

    solution = Solution()

    for nums, expected in test_cases:
        actual = solution.majorityElement(nums)

        if actual == expected:
            print(f"[green]PASS[/green] - {nums}, {expected}")
        else:
            print(f"[red]FAIL[/red] - {nums}, Expected: {expected}, Got: {actual}")

            failed_tests += 1


    if not failed_tests:
        print("[bold green]ALL PASS[/bold green]")
    else:
        print("[bold red]FAILED[/bold red]")

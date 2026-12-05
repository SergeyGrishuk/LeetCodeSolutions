#!/usr/bin/env python3.14


from pprint import pprint


class Solution(object):
    def twoSum(self, nums, target) -> list[int]:
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        candidates: dict[int, int] = {}

        for i, v in enumerate(nums):
            if target - v in candidates:
                return [candidates[target - v], i]

            candidates[v] = i


if __name__ == "__main__":
    test_cases = [
        # (nums, target, expected)
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([-3, 4, 3, 90], 0, [0, 2]),
        ([0, 4, 3, 0], 0, [0, 3]),
        ([-1, -2, -3, -4, -5], -8, [2, 4]),
        ([5, 1, 0], 5, [0, 2]),
        ([10, -4, 7, 1], 6, [0, 1]),
        ([1000000000, -1000000000, 999999999, 1], 1000000000, [2, 3]),
        ([1, 6, 9, 14, 20, 3, 8, 30], 31, [0, 7])
    ]

    failed_tests = 0

    solution = Solution()

    for nums, target, expected in test_cases:
        actual = solution.twoSum(nums, target)

        if actual == expected:
            pprint(f"PASS - {nums}, {target}, {expected}")
        else:
            pprint(f"FAIL - {nums}, {target}, Expected: {expected}, Got: {actual}")

            failed_tests += 1


    if not failed_tests:
        pprint("ALL PASS")
    else:
        pprint("FAILED")

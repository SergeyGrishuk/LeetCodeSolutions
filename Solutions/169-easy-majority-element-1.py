#!/usr/bin/env python3.14


from pprint import pprint


class Solution(object):
    # Problem 169
    # This solution is O(N) time and O(N) space
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        seen: dict[int, int] = {}

        threshold = len(nums) // 2

        for n in nums:
            seen[n] = seen.get(n, 0) + 1

            if seen[n] > threshold:
                return n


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
            pprint(f"PASS - {nums}, {expected}")
        else:
            pprint(f"FAIL - {nums}, Expected: {expected}, Got: {actual}")

            failed_tests += 1


    if not failed_tests:
        pprint("ALL PASS")
    else:
        pprint("FAILED")

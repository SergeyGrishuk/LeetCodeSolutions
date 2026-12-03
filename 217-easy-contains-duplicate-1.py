#!/usr/bin/env python3.14


from pprint import pprint


class Solution(object):
    # Solves in O(N) time and O(N) space
    # 
    # Another approach might be to first sort the list and check each number with it's neighbor,
    # so space complexity will O(1) but time will grow to O(N log(N))
    #
    # Another approach is to compare len(set(nums)) with len(nums), but that approach won't return early

    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        
        seen: set[int] = set()

        for n in nums:
            if n in seen:
                return True

            seen.add(n)

        return False


if __name__ == "__main__":
    test_cases = [
        # (nums, expected)
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([1], False),
        ([1, 1], True),
        ([1, 2], False),
        ([0], False),
        ([0, 0], True),
        ([-1, 1], False),
        ([-3, -2, -1, 0, 1, 2, 3], False),
        ([-5, 3, 0, 7, -5], True),
        ([7, 7, 1, 2, 3, 4], True),
        ([1, 2, 3, 4, 7, 7], True),
        ([1, 2, 5, 3, 5, 4], True),
        ([5, 5, 5, 5, 5], True),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], False),
        ([3, 1, 4, 15, 9, 2, 6, 5, 35, 8, 97, 93, 23, 84, 62], False),
        ([1000000000, -1000000000], False),
        ([999999999, 1000000000, -999999999, -1000000000], False),
        ([-1000000000, 0, 1000000000, -1000000000], True)
    ]

    failed_tests = 0

    solution = Solution()

    for nums, expected in test_cases:
        actual = solution.containsDuplicate(nums)

        if actual == expected:
            pprint(f"PASS - {nums}, {expected}")
        else:
            pprint(f"FAIL - {nums}, Expected: {expected}, Got: {actual}")

            failed_tests += 1


    if not failed_tests:
        pprint("ALL PASS")
    else:
        pprint("FAILED")

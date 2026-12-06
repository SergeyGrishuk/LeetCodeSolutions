#!/usr/bin/env python3.14


from rich import print


class Solution:
	# Problem 238
	#
	# Follow up: Can you solve the problem in `O(1)` extra space complexity?
	# (The output array does not count as extra space for space complexity analysis.)
	#
	# This solution is O(N) time and O(1) space (not including the `answer` list)
	def productExceptSelf(self, nums: list[int]) -> list[int]:
		answer: list[int] = [1 for x in range(len(nums))]
		temp_product: int = 1

		# Calculate left pass
		for i in range(1, len(nums)):
			answer[i] = answer[i - 1] * nums[i - 1]

		# Calculate right pass and final result
		for i in range(len(nums) - 2, -1, -1):
			temp_product *= nums[i + 1]
			answer[i] *= temp_product

		return answer


def main():
	test_cases = [
		# (arg1, ..., expected)
		([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
        ([2, 3], [3, 2]),
        ([1, 1], [1, 1]),
        ([5, -5], [-5, 5]),
        ([0, 4], [4, 0]),
        ([0, 2, 3, 4], [24, 0, 0, 0]),
        ([2, 3, 4, 0], [0, 0, 0, 24]),
        ([2, 0, 4, 5], [0, 40, 0, 0]),
        ([3, 0, 2, 0, 5], [0, 0, 0, 0, 0]),
        ([4, 0, 0, 7], [0, 0, 0, 0]),
        ([0, 0, 0, 0], [0, 0, 0, 0]),
        ([-2, 3, 4], [12, -8, -6]),
        ([-2, -3, 4], [-12, -8, 6]),
        ([-2, -3, -4], [12, 8, 6]),
        ([-1, -2, -3, -4], [-24, -12, -8, -6]),
        ([-5, 0, 2], [0, -10, 0]),
        ([1, -1, 1, -1], [1, -1, 1, -1]),
        ([1, 1, 1, 1, 1], [1, 1, 1, 1, 1]),
        ([1, 1, 7, 1, 1], [7, 7, 1, 7, 7]),
        ([2, 2, 2, 2], [8, 8, 8, 8]),
        ([3, 3, 5, 5], [75, 75, 45, 45]),
        ([30, 30], [30, 30]),
        ([-30, 30], [30, -30]),
        ([30, -30, 1], [-30, 30, -900]),
        ([30, 30, 30, 30, 30, 30], [24300000, 24300000, 24300000, 24300000, 24300000, 24300000]),
        ([1, 2, 3, 4, 5, 6], [720, 360, 240, 180, 144, 120]),
        ([6, 5, 4, 3, 2, 1], [120, 144, 180, 240, 360, 720]),
        ([2, -1, 3, 1, -2, 4, 1, -3], [-72, 144, -48, -144, 72, -36, -144, 48]),
        ([1, 2, 1, 2, 1, 2, 1, 2, 1, 2], [32, 16, 32, 16, 32, 16, 32, 16, 32, 16])
	]

	failed_tests = 0

	solution = Solution()

	for nums, expected in test_cases:
		actual = solution.productExceptSelf(nums)

		if actual == expected:
			print(f"[green]PASS[/green] - {nums}, {expected}")
		else:
			print(f"[red]FAIL[/red] - {nums}, Expected: {expected}, Got: {actual}")

			failed_tests += 1


	if not failed_tests:
		print("[bold green]ALL PASS[/bold green]")
	else:
		print("[bold red]FAILED[/bold red]")


main()

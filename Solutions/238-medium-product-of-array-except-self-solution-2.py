#!/usr/bin/env python3.14


from rich import print


class Solution:
	# Problem 238
	#
	# You must write an algorithm that runs in `O(n)` time and without using the division operation.
	#
	# This solution is O(N) time and O(N) space
	def productExceptSelf(self, nums: list[int]) -> list[int]:
		left_pass: list[int] = [1 for x in range(len(nums))]
		right_pass: list[int] = [1 for x in range(len(nums))]

		answer: list[int] = [1 for x in range(len(nums))]


		# Calculate left pass
		for i in range(1, len(nums)):
			left_pass[i] = left_pass[i - 1] * nums[i - 1]

		# Calculate right pass
		for i in range(len(nums) - 2, -1, -1):
			right_pass[i] = right_pass[i + 1] * nums[i + 1]

		# Final pass for answer list
		for i in range(len(nums)):
			answer[i] = right_pass[i] * left_pass[i]

		return answer


def main():
	test_cases = [
		# (arg1, ..., expected)
		([1, 2, 3, 4], [24, 12, 8, 6])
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

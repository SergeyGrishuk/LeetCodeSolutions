#!/usr/bin/env python3.14


from rich import print


class Solution:
	# Problem 392
	#
	# This solution is O(N) time and O(1) space
	def isSubsequence(self, s: str, t: str) -> bool:
		index_s = 0
		index_t = 0

		while index_s < len(s) and index_t < len(t):
			if s[index_s] == t[index_t]:
				index_s += 1

			index_t += 1

		return index_s == len(s)


if __name__ == "__main__":
	test_cases = [
		# (s, t, expected)
		("abc", "ahbgdc", True),
        ("axc", "ahbgdc", False),
        ("", "", True),
        ("", "abc", True),
        ("a", "", False),
        ("a", "a", True),
        ("a", "b", False),
        ("abc", "abc", True),
        ("abcd", "abc", False),
        ("ace", "abcde", True),
        ("acb", "abc", False),
        ("abc", "abcxyz", True),
        ("xyz", "abcxyz", True),
        ("az", "abcxyz", True),
        ("bb", "ahbgdc", False),
        ("aaa", "aabaa", True),
        ("abab", "aabb", False),
        ("zab", "abab", False),
        ("abz", "abcxy", False),
        ("leetcode", "lxexextxcxoxdxe", True)
	]

	failed_tests = 0

	solution = Solution()

	for s, t, expected in test_cases:
		actual = solution.isSubsequence(s, t)

		if actual == expected:
			print(f"[green]PASS[/green] - {s}, {t}, {expected}")
		else:
			print(f"[red]FAIL[/red] - {s}, {t}, Expected: {expected}, Got: {actual}")

			failed_tests += 1


	if not failed_tests:
		print("[bold green]ALL PASS[/bold green]")
	else:
		print("[bold red]FAILED[/bold red]")

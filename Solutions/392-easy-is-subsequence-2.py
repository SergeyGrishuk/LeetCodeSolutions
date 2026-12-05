#!/usr/bin/env python3.14


from bisect import bisect_right

from rich import print


class Solution:
	# Problem 392
	#
	# Follow up: Suppose there are lots of incoming s, say s1, s2, ..., sk where k >= 10^9,
	# and you want to check one by one to see if t has its subsequence.
	# In this scenario, how would you change your code?

	def __init__(self, t: str) -> None:
		self.positions: dict[str, list[int]] = {}

		for i, c in enumerate(t):
			if c in self.positions:
				self.positions[c].append(i)
			else:
				self.positions[c] = [i]

	# Solution pseudo code
	# Build a dict (hashmap from `t`), where the keys are the chars from `t`, and the values are lists of indexes where that char appears in `t`.
	# Then, init an index value of the "last used" `t` index starting from `-1`.
	# Then, for each char of `s`, check that it's appearance in `t` is greater than the last seen index.
	# The check for the index should be done as a binary search for complexity reasons.
	def isSubsequence(self, s: str) -> bool:
		t_last_used: int = -1

		for c in s:
			if c not in self.positions:
				return False

			char_indexes: int = self.positions[c]
			bisect_index: int = bisect_right(char_indexes, t_last_used)

			if bisect_index == len(char_indexes): # Also possible with try/except
				return False

			t_last_used = char_indexes[bisect_index]

		return True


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
        ("leetcode", "lxexextxcxoxdxe", True),
        ("ab", "xba", False),
        ("ba", "aba", True),
        ("aa", "a", False),
    ]

    failed_tests = 0

    # One object per test case, built from that case's `t`
    for s, t, expected in test_cases:
        solution = Solution(t)
        actual = solution.isSubsequence(s)

        if actual == expected:
            print(f"[green]PASS[/green] - {s!r}, {t!r}, {expected}")
        else:
            print(f"[red]FAIL[/red] - {s!r}, {t!r}, Expected: {expected}, Got: {actual}")

            failed_tests += 1

    # Reuse: one object, many queries (the scenario from the follow-up)
    reuse_t = "ahbgdc"
    reuse_cases = [
        # (s, expected)
        ("abc", True),
        ("axc", False),
        ("abc", True),  # Same query again, must give the same answer
        ("bb", False),
        ("", True),
        ("ahbgdc", True),
        ("hgc", True),
        ("cdg", False),
    ]

    solution = Solution(reuse_t)

    for s, expected in reuse_cases:
        actual = solution.isSubsequence(s)

        if actual == expected:
            print(f"[green]PASS[/green] - reuse {s!r}, {reuse_t!r}, {expected}")
        else:
            print(f"[red]FAIL[/red] - reuse {s!r}, {reuse_t!r}, Expected: {expected}, Got: {actual}")

            failed_tests += 1

    if not failed_tests:
        print("[bold green]ALL PASS[/bold green]")
    else:
        print("[bold red]FAILED[/bold red]")
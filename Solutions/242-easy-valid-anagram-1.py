#!/usr/bin/env python3.14


from pprint import pprint
from collections import Counter


class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        if len(s) != len(t):
            return False

        letters: dict[str, int] = {}

        for char in s:
            letters[char] = letters.get(char, 0) + 1

        for char in t:
            if char not in letters:
                return False

            if letters[char] == 1:
                del letters[char]
            else:
                letters[char] -= 1

        return not letters

    # An example of a solution using Counter from collections
    def isAnagram2(self, s, t):
        return Counter(s) == Counter(t)


if __name__ == "__main__":
    test_cases = [
        # (s, t, expected)
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "a", True),
        ("a", "b", False),
        ("ab", "ba", True),
        ("a", "aa", False),
        ("aa", "a", False),
        ("abc", "ab", False),
        ("ab", "abc", False),
        ("aabbcc", "aabbc", False),
        ("aab", "abb", False),
        ("abc", "abd", False),
        ("aaaa", "aaab", False),
        ("aaaa", "aaaa", True),
        ("abcd", "dcba", True),
        ("aabbcc", "abcabc", True),
        ("listen", "silent", True),
        ("triangle", "integral", True),
        ("conversation", "conservation", True),
        ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba", True)
    ]

    failed_tests = 0

    solution = Solution()

    for s, t, expected in test_cases:
        actual = solution.isAnagram(s, t)

        if actual == expected:
            pprint(f"PASS - {s}, {t}, {expected}")
        else:
            pprint(f"FAIL - {s}, {t}, Expected: {expected}, Got: {actual}")

            failed_tests += 1


    if not failed_tests:
        pprint("ALL PASS")
    else:
        pprint("FAILED")

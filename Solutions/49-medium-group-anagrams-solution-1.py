#!/usr/bin/env python3.14


from rich import print


class Solution:
    # Problem 49
    #
    # This solution uses O(N^2) time and O(N) space
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups_s: list[list[str]] = []
        groups_d: list[list[dict[str, int]]] = []

        for s in strs:
            count_d: dict[str, int] = {}

            for char in s:
                count_d[char] = count_d.get(char, 0) + 1

            for group_d, group_s in zip(groups_d, groups_s):
                if group_d and count_d == group_d[0]:
                    group_d.append(count_d)
                    group_s.append(s)

                    break
            else:
                groups_d.append([count_d])
                groups_s.append([s])

        return groups_s


def normalize(groups):
    return sorted(sorted(group) for group in groups)


def main():
    test_cases = [
        # (arg1, ..., expected)
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["", ""], [["", ""]]),
        (["", "a"], [[""], ["a"]]),
        (["", "b", ""], [["", ""], ["b"]]),
        (["a", "b", "c"], [["a"], ["b"], ["c"]]),
        (["a", "a"], [["a", "a"]]),
        (["a", "b", "a"], [["a", "a"], ["b"]]),
        (["abc", "def", "ghi"], [["abc"], ["def"], ["ghi"]]),
        (["ab", "abc", "abcd"], [["ab"], ["abc"], ["abcd"]]),
        (["abc", "bca", "cab", "acb", "bac", "cba"], [["abc", "acb", "bac", "bca", "cab", "cba"]]),
        (["listen", "silent", "enlist", "tinsel", "inlets"], [["enlist", "inlets", "listen", "silent", "tinsel"]]),
        (["aaa", "aaa", "aaa"], [["aaa", "aaa", "aaa"]]),
        (["aab", "abb"], [["aab"], ["abb"]]),
        (["a", "aa", "aaa"], [["a"], ["aa"], ["aaa"]]),
        (["ab", "aab", "abb", "ba"], [["aab"], ["ab", "ba"], ["abb"]]),
        (["abab", "aabb", "abbb", "baba"], [["aabb", "abab", "baba"], ["abbb"]]),
        (["ac", "bb"], [["ac"], ["bb"]]),
        (["ad", "bc"], [["ad"], ["bc"]]),
        (["duh", "ill"], [["duh"], ["ill"]]),
        (["bdddddddddd", "bbbbbbbbbbc"], [["bbbbbbbbbbc"], ["bdddddddddd"]]),
        (["abc", "cba", "ab", "ba", "a"], [["a"], ["ab", "ba"], ["abc", "cba"]]),
        (["rat", "tar", "art", "car", "arc", "bat", "tab"], [["arc", "car"], ["art", "rat", "tar"], ["bat", "tab"]]),
        (["stop", "pots", "tops", "opts", "post", "spot", "abc"], [["abc"], ["opts", "post", "pots", "spot", "stop", "tops"]]),
        (["cat", "act", "dog", "god", "odg", "tac", "bird"], [["act", "cat", "tac"], ["bird"], ["dog", "god", "odg"]]),
        (["abc", "x", "y", "z", "cab"], [["abc", "cab"], ["x"], ["y"], ["z"]]),
        (["ab", "cd", "ba", "dc", "ab"], [["ab", "ab", "ba"], ["cd", "dc"]]),
        (["aaaaaaaaab", "baaaaaaaaa", "aaaaabaaaa"], [["aaaaaaaaab", "aaaaabaaaa", "baaaaaaaaa"]]),
        (["abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba"], [["abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba"]])
    ]

    failed_tests = 0

    solution = Solution()

    for strs, expected in test_cases:
        # actual = solution.groupAnagrams(strs)

        actual = normalize(solution.groupAnagrams(strs))
        expected = normalize(expected)

        if actual == expected:
            print(f"[green]PASS[/green] - {strs}, {actual}")
        else:
            print(f"[red]FAIL[/red] - {strs}, Expected: {expected}, Got: {actual}")

            failed_tests += 1


    if not failed_tests:
        print("[bold green]ALL PASS[/bold green]")
    else:
        print("[bold red]FAILED[/bold red]")


if __name__ == "__main__":
    main()

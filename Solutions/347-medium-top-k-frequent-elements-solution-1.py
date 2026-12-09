#!/usr/bin/env python3.14


from rich import print


class Solution:
    # Problem 347
    #
    # This solution covers the follow up and uses O(N) time and O(N) space
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        nums_d: dict[int, int] = {}
        buckets: list[list[int]] = [[] for x in nums]
        answer: list[int] = []

        for n in nums:
            nums_d[n] = nums_d.get(n, 0) + 1

        for key, value in nums_d.items():
            buckets[value - 1].append(key)

        for bucket in reversed(buckets):
            for i in bucket:
                answer.append(i)

                if len(answer) == k:
                    return answer


def normalize(groups):
    return sorted(sorted(group) for group in groups)


def main():
    test_cases = [
        # (arg1, ..., expected)
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1]),
        ([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, [1, 2]),
        ([0], 1, [0]),
        ([7, 7], 1, [7]),
        ([1, 2], 2, [1, 2]),
        ([1, 2, 3], 3, [1, 2, 3]),
        ([4, 4, 5, 5, 6, 6], 3, [4, 5, 6]),
        ([1, 1, 2], 2, [1, 2]),
        ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5]),
        ([1, 2, 2, 3, 3, 3], 1, [3]),
        ([5, 5, 5, 5], 1, [5]),
        ([1, 2, 3, 4, 4], 1, [4]),
        ([4, 1, 4, 2, 4, 3, 4], 1, [4]),
        ([0, 0, 1], 1, [0]),
        ([-1, -1, -2, -2, -2, 3], 2, [-2, -1]),
        ([-1, 1, -1, 1, -1, 0], 2, [-1, 1]),
        ([0, 0, 0, -5, -5, 7], 2, [-5, 0]),
        ([1, 2, 3, 1, 2, 1], 2, [1, 2]),
        ([1, 2, 2, 3, 3, 3, 4, 4, 4, 4], 2, [3, 4]),
        ([1, 1, 1, 1, 2, 2, 2, 3, 3, 4], 3, [1, 2, 3]),
        ([9, 9, 9, 1, 1, 5], 2, [1, 9]),
        ([1, 1, 2, 2, 3], 2, [1, 2]),
        ([1, 1, 1, 2, 3], 1, [1]),
        ([1, 1, 2, 2, 3, 4], 2, [1, 2]),
        ([1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 3], 2, [2, 3]),
        ([6, 6, 6, 7, 7, 7, 7], 1, [7]),
        ([10000, 10000, -10000], 1, [10000]),
        ([-10000, -10000, 10000], 1, [-10000]),
        ([10000, -10000, 10000, -10000, 0], 2, [-10000, 10000]),
    ]

    failed_tests = 0

    solution = Solution()

    for nums, k, expected in test_cases:
        actual = solution.topKFrequent(nums, k)

        # actual = normalize(solution.topKFrequent(nums, k))
        # expected = normalize(expected)

        if sorted(actual) == sorted(expected):
            print(f"[green]PASS[/green] - {nums}, {k}, {actual}")
        else:
            print(f"[red]FAIL[/red] - {nums}, {k}, Expected: {expected}, Got: {actual}")

            failed_tests += 1


    if not failed_tests:
        print("[bold green]ALL PASS[/bold green]")
    else:
        print("[bold red]FAILED[/bold red]")


if __name__ == "__main__":
    main()

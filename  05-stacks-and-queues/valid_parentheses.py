
"""
Problem: Two Sum

Description:
Given an array of integers nums and an integer target,
return the indices of two numbers that add up to target.

Approach:
Hash Map

Time Complexity: O(n)
Space Complexity: O(n)
"""

def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9

    result = two_sum(nums, target)

    print(result)  # [0, 1]

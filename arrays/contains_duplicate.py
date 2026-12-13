"""
Contains Duplicate (LeetCode 217)

Problem statement:
Given an integer array nums, return true if any value appears at least twice
in the array, and return false if every element is distinct.

Examples:

Input: nums = [1, 2, 3, 1]
Output: true

Input: nums = [1, 2, 3, 4]
Output: false

Input: nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
Output: true

Constraints:
- 1 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9

Target complexity:
- Time: O(n)
- Space: O(n)
"""

def contains_duplicate(li):
    items_set = set()
    for items in li:
        if items in items_set:
            return [True, items]
        items_set.add(items)
    return False


li = [3, 2, 0, 0, 5, 9, 1]
result = contains_duplicate(li)
print(result)


"""
Key takeaway: When you only need to know whether something exists, use a Hash Set. When you need to associate additional information with something, use a Hash Map.
"""
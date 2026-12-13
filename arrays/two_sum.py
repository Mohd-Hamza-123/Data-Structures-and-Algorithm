
# time = O(n) , space = O(n)

def two_sum(li, target):
    num_to_index = {}
    for index, element in enumerate(li):
        complement = target - element
        if complement in num_to_index:
            return [num_to_index[complement], index]

        num_to_index[element] = index


li = [1, 2, 7, 11, 15]
target = 9
result = two_sum(li=li, target=target)
print(result)

'''
 Important Points
 Instead of repeatedly searching for a number, remember the elements you've already visited so you an look them up quickly.
 Here are some problems worth learning after Two Sum.

 Problem                  | What you learn
 -------------------------|-----------------------------------
 Two Sum                  | Complement search
 Contains Duplicate       | Hash Set / existence checking
 Valid Anagram            | Character frequency counting
 First Unique Character   | Frequency mapping
 Group Anagrams           | Hash Map with grouping
 Subarray Sum Equals K    | Prefix Sum + Hash Map
 4Sum II                  | Frequency mapping and pair sums

 These are available on LeetCode.
'''
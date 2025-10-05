# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    # Given a list of integers, return the value that appears most frequently.
    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1
    most_frequent_num = max(counts, key=counts.get)
    return most_frequent_num

print(most_frequent([1, 3, 2, 3, 4, 1, 3]))

       

    

"""
Time and Space Analysis for problem 1:
- Best-case: O(n) - Even in the best case, we need to look at all numbers to count them
- Worst-case: O(n) - It's linear time to count and find max
- Average-case: O(n) - It doesn't matter, as counting and finding max is linear
- Space complexity: O(n) - We store counts for each unique number
- Why this approach? It's efficient to count those lists, we use dictionary to keep constant-time
- Could it be optimized? I don't know to be honest, if there is something better please let me know. Maybe I didn't learn it yet.
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

print(remove_duplicates([4, 5, 4, 6, 5, 7]))
"""
Time and Space Analysis for problem 2:
- Best-case: O(n) - We still need to look at all elements to make sure it's unique
- Worst-case: O(n) - It's a linear scan to check and add to set, basically same as the last problem
- Average-case: O(n) - It doesn't matter, as we need to check all elements
- Space complexity: seen store unique elements, and result makes sure it preserves order. 
- Why this approach? To preserve order, we need to use a list. To check for duplicates efficiently, we use a set.
- Could it be optimized? As the last problem, not that I know of.
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    for a in range(len(nums)):
        for b in range(a + 1, len(nums)):
            if nums[a] + nums[b] == target:
                print((nums[a], nums[b]))

print(find_pairs([1, 2, 3, 4], 5))



"""
Time and Space Analysis for problem 3:
- Best-case: O(n²) - We have to check all pairs
- Worst-case: O(n²) - Same as best case, we have to check all pairs
- Average-case: O(n²) - The numbers grow quadratically with input size
- Space complexity: O(1) - We are not using any extra space that grows with input size
- Why this approach? Check all unique pairs without repeating
- Could it be optimized? Maybe if you use a set to track complements.
"""
def find_pairs_optimized(nums, target):
    seen = set()
    pairs = set()
    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.add((complement, num))
        seen.add(num)
    return pairs

print(find_pairs_optimized([1, 2, 3, 4], 5))

""" Best and worst case time complexity for optimized version:
- Best-case: O(n) - We only need to traverse the list once
- Worst-case: O(n) - Same as best case, we traverse the list once
- Average-case: O(n) - It doesn't matter, as we need to process all elements
- Space complexity: O(n) - seen stores all input numbers, and pairs stores found pairs
- Why this approach? Each element is processed once, and we use sets for O(1) lookups
"""

# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    lst = []
    capacity = 1
    for i in range(n):
        if len(lst) == capacity:
            capacity *= 2
            print(f"Resizing: New capacity is {capacity}")
        lst.append(i)
    return lst

print(add_n_items(6))
"""
Time and Space Analysis for problem 4:
- When do resizes happen? When the list reaches its current capacity.
- What is the worst-case for a single append? O(n) - When we need to resize, we copy all elements to the new list.
- What is the amortized time per append overall? O(1) - Because resizing happens infrequently, the average time per append remains constant.
- Space complexity: O(n) - We store all n elements in the list.
- Why does doubling reduce the cost overall? Because it shortens the frequency of resizing operations.
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    list_of_totals = []
    total = 0
    for num in nums:
        total += num
        list_of_totals.append(total)
    return list_of_totals

print(running_total([1, 2, 3, 4]))

"""
Time and Space Analysis for problem 5:
- Best-case: O(n) - We need to look at all elements to compute the running total
- Worst-case: O(n) - Same as best case, we have to look at all elements
- Average-case: O(n) - It doesn't matter, as we need to process all elements
- Space complexity: O(n) - We store the running totals in a new list
- Why this approach? We need to keep a running sum and append it to the result list
- Could it be optimized? I don't think so, we need to look at all elements anyway. Just if there is something that I don't know yet.
"""

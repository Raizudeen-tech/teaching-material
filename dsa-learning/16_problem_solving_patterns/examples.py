"""
Phase 16: Problem-Solving Patterns & Mock Interviews - Examples
================================================================
Run this file to see examples in action:
    python examples.py
"""

# ==========================================
# Example 1: Problem-Solving Walkthrough
# ==========================================
# Problem: Given an array of integers nums and an integer target, 
# return indices of the two numbers such that they add up to target.

def twoSum(nums: list[int], target: int) -> list[int]:
    # 1. Understand the problem
    # Q: Can there be negative numbers? A: Yes.
    # Q: Is the array sorted? A: No.
    # Q: Is there exactly one solution? A: Yes.
    
    # 2. Identify the pattern
    # We need to find pairs. A Hash Map is great for looking up complements.
    
    # 3. Plan approach
    # Iterate through the array. For each number, calculate its complement (target - num).
    # If complement is in the map, we found our pair. Otherwise, add num to map.
    
    # 4. Code
    seen = {} # val -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
        
    return []

print("=== Example 1: Problem-Solving Walkthrough ===")
print("Two Sum for [2, 7, 11, 15], target=9:", twoSum([2, 7, 11, 15], 9))


# ==========================================
# Example 2: Pattern Matching Checklist
# ==========================================
def identify_pattern(problem_description: str) -> str:
    desc = problem_description.lower()
    if "sorted" in desc and "find" in desc:
        return "Binary Search or Two Pointers"
    elif "top k" in desc or "kth largest" in desc:
        return "Heap (Priority Queue)"
    elif "shortest path" in desc:
        return "BFS"
    elif "combinations" in desc or "permutations" in desc:
        return "Backtracking"
    else:
        return "Needs more analysis (Try Brute Force first)"

print("\n=== Example 2: Pattern Matching ===")
print("Pattern for 'Find the top k frequent elements':", identify_pattern("Find the top k frequent elements"))
print("Pattern for 'Find the shortest path in a maze':", identify_pattern("Find the shortest path in a maze"))


# ==========================================
# Example 3: Edge Case Checklist
# ==========================================
# When testing your code, mentally check these:
edge_cases_to_consider = [
    "Empty input (e.g., [], \"\", None)",
    "Single element input (e.g., [1])",
    "All elements the same (e.g., [2,2,2])",
    "Negative numbers / Zero",
    "Extremely large inputs (Integer overflow in some languages)",
    "Disconnected components (Graph problems)",
    "Cyclic references (Graph/Linked List problems)"
]

print("\n=== Example 3: Edge Cases Checklist ===")
for i, case in enumerate(edge_cases_to_consider, 1):
    print(f"{i}. {case}")

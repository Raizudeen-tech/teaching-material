"""
Phase 1: Big O Notation & Complexity Analysis - Solutions
==================================
⚠️  TRY THE EXERCISES FIRST before looking at these solutions!

These are reference solutions. There may be multiple valid approaches.
"""

def complexity_one():
    # The function has two separate, non-nested loops.
    # O(n) + O(n) = O(2n), which simplifies to O(n).
    return "O(n)"

def complexity_two():
    # The input n is halved in each step.
    # This signifies a logarithmic time complexity.
    return "O(log n)"

def complexity_three():
    # The function iterates through all elements of an N x M matrix.
    # If the matrix is N x N, it's O(n^2).
    # Generally, it's O(R * C) where R is rows and C is columns.
    return "O(n^2)" # Assuming N x N matrix

# Space Complexity: O(1)
# Time Complexity: O(n)
def calculate_average(nums):
    if not nums:
        return 0
    total = 0
    for num in nums:
        total += num
    return total / len(nums)

# Space Complexity: O(n)
# Time Complexity: O(n)
def has_duplicates_optimized(names):
    seen = set()
    for name in names:
        if name in seen:
            return True
        seen.add(name)
    return False

if __name__ == "__main__":
    print("Solutions file for Phase 1 loaded.")
